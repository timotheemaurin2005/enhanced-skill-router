#!/usr/bin/env python3
"""Facts about a Claude Code setup, as JSON. Reads local files only; makes no network calls.

  scan.py [--project DIR] [--days N]   setup, usage counts, token efficiency, storage, repo log, memory file paths
  scan.py search WORD [WORD ...]       find plugins in the catalogs Claude Code already cached

Never prints prompt text, tool inputs, hook commands, connector settings or paths of files the user worked on.
A value of null means "unknown" (the source is missing), never zero.
"""
import argparse
import json
import os
import re
import shutil
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

from coach import counts

CUSTOM = os.environ.get("CLAUDE_CONFIG_DIR")
CONFIG = Path(CUSTOM) if CUSTOM else Path.home() / ".claude"
STATE = (CONFIG if CUSTOM else Path.home()) / ".claude.json"
CONNECTOR_NAME = re.compile(r'## (\S+)\s+This connector is named "([^"]+)"')


def load(path):
    """Parsed JSON object, or None when the file is missing, unreadable or not an object."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def section(data, key):
    value = (data or {}).get(key)
    return value if isinstance(value, dict) else {}


def day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).date().isoformat() if ms else None


def usage_of(table, name):
    """Recorded uses; null when Claude Code has no counter table at all."""
    if table is None:
        return {"uses": None, "last_used": None}
    row = table.get(name) or {}
    uses = row.get("usageCount", 0)
    # lastUsedAt is also set at install time, so it means nothing without a use.
    return {"uses": uses, "last_used": day(row.get("lastUsedAt")) if uses else None}


def catalog_costs():
    return section(section(load(CONFIG / "plugins/plugin-catalog-cache.json"), "catalog"), "plugins")


def always_on(entry):
    costs = [c.get("always_on") for c in section(entry, "tokens").values() if isinstance(c, dict)]
    return max((c for c in costs if c is not None), default=None)


def installed_ids():
    data = load(CONFIG / "plugins/installed_plugins.json")
    return None if data is None else section(data, "plugins")


def listing(root):
    """{name: estimated tokens} for what a plugin or skills folder adds to every session.

    Claude sees each name and description up front. At 3 characters per token this lands within about 25% of `claude plugin details`.
    """
    found = {}
    for f in [*root.glob("skills/*/SKILL.md"), *root.glob("agents/*.md"), *root.glob("commands/*.md")]:
        parts = f.read_text(encoding="utf-8", errors="replace").split("---", 2)
        # Description runs to the next top-level key, so folded multi-line text is included.
        text = re.search(r"^description:(.*?)(?=^[\w-]+:|\Z)", parts[1] if len(parts) == 3 else "", re.M | re.S)
        name = f.parent.name if f.name == "SKILL.md" else f.stem
        found[name] = round((len(name) + len(text.group(1).strip() if text else "")) / 3)
    return found


def scan_setup(project):
    state = load(STATE)
    settings = [load(p) or {} for p in (
        CONFIG / "settings.json", project / ".claude/settings.json", project / ".claude/settings.local.json")]
    enabled = {}
    hooks = Counter()
    for s in settings:
        enabled.update(section(s, "enabledPlugins"))
        for event, groups in section(s, "hooks").items():
            hooks[event] += sum(len(g.get("hooks", [])) for g in groups if isinstance(g, dict))

    plugin_uses = state.get("pluginUsage") if state else None
    skill_uses = state.get("skillUsage") if state else None
    installed, sources = installed_ids(), {}

    def describe(name, root, uses, **extra):
        items = listing(root)
        for item in items:
            sources.setdefault(item, []).append(name)
        return dict(name=name, **extra, estimated_always_on_tokens=sum(items.values()), provides=sorted(items), **uses)

    plugins = None if installed is None else [
        describe(pid, Path(rows[0].get("installPath", "")) if rows else Path("/nonexistent"),
                 usage_of(plugin_uses, pid), enabled=bool(enabled.get(pid)))
        for pid, rows in sorted(installed.items())]
    # Plugins and skills added on claude.ai are copied here and load without appearing in `claude plugin list`.
    synced = []
    for manifest in sorted(CONFIG.glob("plugins/synced/[!.]*/*/.claude-plugin/plugin.json")):
        name = (load(manifest) or {}).get("name") or "unnamed"
        synced.append(describe(name, manifest.parents[1], usage_of(plugin_uses, f"{name}@inline")))

    skills = []
    for scope, pattern in (("user", CONFIG.glob("skills/*/SKILL.md")),
                           ("project", project.glob(".claude/skills/*/SKILL.md")),
                           ("claude.ai", CONFIG.glob("skills/synced/[!.]*/*/SKILL.md"))):
        for f in sorted(pattern):
            name = f.parent.name
            sources.setdefault(name, []).append(scope)
            counter = f"anthropic-skills:{name}" if scope == "claude.ai" else name
            skills.append(dict(name=name, scope=scope, **usage_of(skill_uses, counter)))

    connectors = set(section(state, "mcpServers")) | set(section(load(project / ".mcp.json"), "mcpServers"))
    connectors |= set(section(section(section(state, "projects"), str(project)), "mcpServers"))
    ever = (state or {}).get("claudeAiMcpEverConnected") or []
    known = {p["name"] for p in plugins or []} | {f"{p['name']}@inline" for p in synced}
    # Loaded by the desktop app or built in: no files to inspect here, only counters.
    others = {n: usage_of(plugin_uses, n) for n in plugin_uses or {} if n not in known and not n.endswith("@builtin")}
    return {"plugins": plugins, "plugins_from_claude_ai": synced, "other_plugins_seen": others,
            "skills": skills, "same_name_in_several_places": {n: w for n, w in sources.items() if len(w) > 1},
            "configured_connectors": sorted(connectors),
            "claude_ai_connectors_ever_connected": sorted(ever), "hooks_in_settings": dict(hooks)}


def blocks(record):
    content = section(record, "message").get("content")
    return [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []


def is_human_prompt(d):
    if d.get("isMeta") or d.get("isCompactSummary") or d.get("isSidechain"):
        return False
    if (d.get("origin") or {}).get("kind", "human") != "human":
        return False
    if any(b.get("type") == "tool_result" for b in blocks(d)):
        return False
    text = section(d, "message").get("content")
    if not isinstance(text, str):
        text = next((b.get("text", "") for b in blocks(d) if b.get("type") == "text"), "")
    return not text.startswith(("[Request interrupted", "<local-command", "<bash-"))


def scan_logs(days):
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    root = CONFIG / "projects"
    if not root.is_dir():
        return None
    requests, tool_names, results, prompts, sessions, stamps = {}, {}, {}, set(), set(), []
    interrupted, hook_failures, repeat_reads, names = set(), {}, 0, {}
    for path in root.rglob("*.jsonl"):
        if path.stat().st_mtime < cutoff.timestamp():
            continue
        already_read = set()
        with open(path, encoding="utf-8", errors="replace") as lines:
            for line in lines:
                try:
                    d = json.loads(line)
                    stamp = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
                    if stamp < cutoff:
                        continue
                except (ValueError, KeyError, TypeError, AttributeError):
                    continue
                kind, uid = d.get("type"), d.get("uuid")
                if kind == "assistant":
                    stamps.append(stamp)
                    sessions.add(d.get("sessionId"))
                    # One request spans several lines, and resumed sessions copy lines: keep one per id.
                    requests[d.get("requestId") or uid] = section(d.get("message"), "usage")
                    for b in blocks(d):
                        if b.get("type") != "tool_use" or b.get("id") in tool_names:
                            continue
                        tool_names[b.get("id")] = b.get("name", "")
                        args = section(b, "input")
                        target = args.get("file_path")
                        if b.get("name") == "Read":
                            key = (target, str(args.get("offset")), str(args.get("limit")), str(args.get("pages")))
                            repeat_reads += key in already_read
                            already_read.add(key)
                        elif target:  # the file changed, so reading it again is legitimate
                            already_read = {k for k in already_read if k[0] != target}
                elif kind == "user":
                    for b in blocks(d):
                        if b.get("type") == "tool_result":
                            denied = "user doesn't want to" in str(b.get("content"))[:200]
                            results[b.get("tool_use_id")] = "denied" if denied else bool(b.get("is_error"))
                    if "[Request interrupted by user" in str(section(d, "message").get("content"))[:200]:
                        interrupted.add(uid)
                    elif is_human_prompt(d):
                        prompts.add(uid)
                elif kind == "attachment":
                    a = section(d, "attachment")
                    if a.get("type") == "hook_non_blocking_error":
                        hook = hook_failures.setdefault(a.get("hookName") or a.get("hookEvent"), {"count": 0, "last": ""})
                        hook["count"] += 1
                        hook["last"] = max(hook["last"], stamp.date().isoformat())
                    elif a.get("type") == "mcp_instructions_delta":
                        names.update(CONNECTOR_NAME.findall("\n".join(strings(a))))

    if not requests:
        return None
    total = Counter()
    for u in requests.values():
        for key in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
            total[key] += u.get(key) or 0
    context = total["input_tokens"] + total["cache_creation_input_tokens"] + total["cache_read_input_tokens"]
    connector_calls = Counter()
    for name in tool_names.values():
        if name.startswith("mcp__"):
            server = name.split("__")[1]
            connector_calls[names.get(server, server)] += 1
    failed = Counter(tool_names[i] for i, bad in results.items() if bad is True and i in tool_names)
    per_prompt = lambda n: round(n / len(prompts)) if prompts else None
    return {
        "from": min(stamps).date().isoformat(), "to": max(stamps).date().isoformat(),
        "sessions": len(sessions), "prompts": len(prompts), "model_requests": len(requests),
        "tokens": {"fresh_input": total["input_tokens"], "cache_write": total["cache_creation_input_tokens"],
                   "cache_read": total["cache_read_input_tokens"], "output": total["output_tokens"]},
        "context_read_per_prompt": per_prompt(context), "output_per_prompt": per_prompt(total["output_tokens"]),
        "average_context_per_request": round(context / len(requests)),
        "friction": {"tool_calls": len(tool_names), "tool_errors": sum(failed.values()),
                     "tool_errors_by_tool": dict(failed.most_common(5)),
                     "denied_by_user": sum(v == "denied" for v in results.values()),
                     "interrupted_by_user": len(interrupted), "repeat_reads_of_unchanged_files": repeat_reads,
                     "hook_failures": hook_failures},
        "connector_calls": dict(connector_calls.most_common()),
    }


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (list, dict)):
        for v in value.values() if isinstance(value, dict) else value:
            yield from strings(v)


def memory_files(project):
    """Claude Code keys memory by project path with every non-alphanumeric replaced by '-'."""
    slug = lambda p: re.sub(r"[^A-Za-z0-9]", "-", str(p))
    here = next((d for d in (CONFIG / "projects" / slug(p) / "memory" for p in (project, *project.parents))
                 if d.is_dir()), None)
    others = [d for d in CONFIG.glob("projects/*/memory") if d != here and any(d.glob("*.md"))]
    return {"this_project": [str(f) for f in sorted(here.glob("*.md"))] if here else [],
            "instructions": [str(p) for p in (CONFIG / "CLAUDE.md", project / "CLAUDE.md", project / "CLAUDE.local.md")
                             if p.is_file()],
            "other_projects_with_memory": len(others)}


def folder_mb(root):
    total = 0
    for folder, _, files in os.walk(root):
        for name in files:
            try:
                total += os.lstat(os.path.join(folder, name)).st_size
            except OSError:
                pass  # Files come and go while Claude Code runs.
    return round(total / 1e6, 1)


def scan_storage():
    plugins = [d for pattern in ("marketplaces/*", "cache/*/*") for d in CONFIG.glob("plugins/" + pattern) if d.is_dir()]
    sizes = {str(d.relative_to(CONFIG)): folder_mb(d) for d in plugins}
    return {"disk_free_gb": round(shutil.disk_usage(CONFIG if CONFIG.exists() else Path.home()).free / 1e9, 1),
            "plugins_mb": folder_mb(CONFIG / "plugins"), "session_logs_mb": folder_mb(CONFIG / "projects"),
            "largest_plugin_folders_mb": dict(sorted(sizes.items(), key=lambda x: -x[1])[:5])}


def repo_log(setup):
    """The curated repos shipped with this plugin, each marked with the installed items that already cover it."""
    log = load(Path(__file__).parents[1] / "repos.json")
    if log is None:
        return None
    have = {}
    for p in [*(setup["plugins"] or []), *setup["plugins_from_claude_ai"]]:
        for item in (p["name"].split("@")[0], *p["provides"]):
            have.setdefault(item, set()).add(p["name"])
    for name in setup["other_plugins_seen"]:
        have.setdefault(name.split("@")[0], set()).add(name)
    for s in setup["skills"]:
        have.setdefault(s["name"], set()).add(f"{s['name']} ({s['scope']} skill)")
    for name in setup["configured_connectors"]:
        have.setdefault(name, set()).add(f"{name} (connector)")
    return {"facts_checked": log["checked"], "repos": [
        {**{k: v for k, v in r.items() if k != "names"},
         "installed_as": sorted(set().union(*(have.get(n, set()) for n in r["names"])))} for r in log["repos"]]}


def repeated_tasks():
    """Task labels the optional coach recorded, with the number of sessions. Empty when the coach is off or new."""
    seen = {}
    for f in CONFIG.glob("plugins/data/setup-check*/tasks.jsonl"):
        for label, sessions in counts(f).items():
            seen[label] = seen.get(label, 0) + sessions
    return dict(sorted(((t, n) for t, n in seen.items() if n > 1), key=lambda x: -x[1])[:25])


def repo_link(source):
    if not isinstance(source, dict):
        return None
    url = source.get("url") or (f"https://github.com/{source['repo']}" if source.get("repo") else None)
    return re.sub(r"\.git$", "", url) if url else None


def search(words, limit):
    costs, installed, found = catalog_costs(), installed_ids() or {}, []
    markets = load(CONFIG / "plugins/known_marketplaces.json")
    directory = load(CONFIG / "plugins/plugin-directory-cache-v2.json")
    if markets is None and directory is None:
        return {"results": None, "note": "No plugin catalog cached here."}
    for market, info in (markets or {}).items():
        base = Path(section(markets, market).get("installLocation") or "")
        for p in (load(base / ".claude-plugin/marketplace.json") or {}).get("plugins", []):
            pid = f"{p.get('name')}@{market}"
            found.append({
                "name": p.get("name"), "description": p.get("description") or "", "install_id": pid,
                "installed": pid in installed, "always_on_tokens": always_on(costs.get(pid)),
                "installs": section(costs, pid).get("unique_installs"), "review": f"listed in {market}",
                "repo": repo_link(p.get("source")) or repo_link(section(info, "source"))})
    known = {f["name"].lower() for f in found if f["name"]}
    for p in (directory or {}).get("listings", []):
        if (p.get("name") or "").lower() in known:
            continue
        by = section(section(section(p, "checks"), "review"), "by").get("type")
        found.append({
            "name": p.get("name"), "description": p.get("summary") or "", "install_id": None, "installed": False,
            "always_on_tokens": None, "installs": None, "review": f"reviewed by {by}" if by else "not reviewed",
            "repo": repo_link(section(section(p, "source"), "repository"))})

    patterns = [re.compile(r"\b" + re.escape(w), re.I) for w in words]

    def rank(item):
        hits = sum(bool(p.search(f"{item['name']} {item['description']}")) for p in patterns)
        in_name = sum(bool(p.search(item["name"] or "")) for p in patterns)
        return hits, item["review"] != "not reviewed", in_name, item["installs"] or 0

    ranked = sorted((f for f in found if rank(f)[0]), key=rank, reverse=True)
    for item in ranked[:limit]:
        item["description"] = item["description"][:300]
    return {"matches": len(ranked), "results": ranked[:limit]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", default=os.getcwd())
    ap.add_argument("--days", type=int, default=30)
    sub = ap.add_subparsers(dest="command")
    s = sub.add_parser("search")
    s.add_argument("words", nargs="+")
    s.add_argument("--limit", type=int, default=8)
    args = ap.parse_args()
    if args.command == "search":
        out = search(args.words, args.limit)
    else:
        project = Path(args.project)
        setup = scan_setup(project)
        out = {"setup": setup, "usage": scan_logs(args.days), "storage": scan_storage(), "repo_log": repo_log(setup),
               "repeated_tasks": repeated_tasks(),
               "memory": memory_files(project)}
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
