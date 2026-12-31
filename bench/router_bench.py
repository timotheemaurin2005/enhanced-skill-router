#!/usr/bin/env python3
"""Does the skill router beat Claude Code's own routing? Same setup and prompts, three ways of routing.

  python3 bench/router_bench.py check  --model sonnet            one run per arm, confirms the arms are set up right
  python3 bench/router_bench.py run    --model sonnet --max-usd 15
  python3 bench/router_bench.py report

Only the Skill tool can run. A hook blocks every other tool, so nothing is edited, sent or executed by a prompt.
"""
import argparse
import json
import random
import subprocess
import sys
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUTES = HERE.parent / "plugins/skill-router/routes.md"
# arm: text added at session start
OFF = ("skill-router", "skill-nudge")  # plugins that would add their own text to every arm
ARMS = {"default": None, "nudge": HERE / "nudge.md", "router": ROUTES}
ALLOWED = {"Skill", "ToolSearch"}


def bare(name):
    return name.strip().lstrip("/").split(":")[-1]


def guard():
    if json.load(sys.stdin).get("tool_name") not in ALLOWED:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": "Benchmark run: only skills can load."}}))


def enabled_plugins():
    out = subprocess.run(["claude", "plugin", "list", "--json"], capture_output=True, text=True, check=True).stdout
    return sorted({p["id"] for p in json.loads(out) if p.get("enabled")})


@lru_cache
def account_plugins():
    """Folders of plugins synced from the claude.ai account. They load only with the user's settings, which runs leave out."""
    out = subprocess.run(["claude", "plugin", "list", "--json"], capture_output=True, text=True, check=True).stdout
    on = [p for p in json.loads(out) if p.get("enabled")]
    local = {p["id"].split("@")[0] for p in on if not p["id"].endswith("@synced")} | set(OFF)
    return [p["installPath"] for p in on if p["id"].endswith("@synced") and p["id"].split("@")[0] not in local]


def hidden_skills():
    """Skills the model can load but Claude Code does not list, because people cannot start them."""
    files = [f for d in account_plugins() for f in Path(d).glob("skills/*/SKILL.md")]
    return {f.parent.name for f in files if "user-invocable: false" in f.read_text()}


def settings(arm, plugins):
    text = ARMS[arm]
    hooks = {"PreToolUse": [{"matcher": "*", "hooks": [
        {"type": "command", "command": f'"{sys.executable}" "{Path(__file__).resolve()}" guard'}]}]}
    if text:
        hooks["SessionStart"] = [{"hooks": [{"type": "command", "command": f'cat "{text}"'}]}]
    # The router and nudge plugins are off in every arm: the text comes from the hook above, so the arms differ in that text only.
    return {"enabledPlugins": {p: p.split("@")[0] not in OFF for p in plugins}, "hooks": hooks}


def parse(stream):
    row = {"skills": [], "installed": [], "plugins": [], "cost": 0.0, "error": "no result"}
    for line in stream.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            row["installed"] = sorted({bare(s) for k in ("skills", "slash_commands") for s in e.get(k) or []} | hidden_skills())
            row["plugins"] = sorted(p["name"] for p in e.get("plugins", []))
        elif e.get("type") == "assistant" and not e.get("parent_tool_use_id"):
            for block in e["message"]["content"]:
                if block.get("type") == "tool_use" and block["name"] == "Skill":
                    row["skills"].append(bare(block["input"].get("skill", "")))
        elif e.get("type") == "result":
            row["cost"] = e.get("total_cost_usd") or 0.0
            # Running out of turns is expected. An API error is reported with subtype "success".
            failed = e.get("is_error") and e.get("subtype") != "error_max_turns"
            row["error"] = str(e.get("result") or e.get("subtype"))[:200] if failed else None
    return row


def one(arm, prompt, model, plugins):
    with tempfile.TemporaryDirectory() as empty:
        cmd = ["claude", "-p", prompt, "--model", model, "--output-format", "stream-json", "--verbose", "--max-turns", "3",
               "--no-session-persistence", "--strict-mcp-config", "--permission-mode", "dontAsk",
               # Leaves out personal hooks and CLAUDE.md, so a run writes no handoff notes. Plugins are passed in settings.
               "--setting-sources", "project", "--settings", json.dumps(settings(arm, plugins)),
               *(x for d in account_plugins() for x in ("--plugin-dir", d))]
        try:
            done = subprocess.run(cmd, cwd=empty, capture_output=True, text=True, timeout=300, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return {**parse(""), "error": "timeout"}, ""
    row = parse(done.stdout)
    if row["error"] == "no result":
        row["error"] = (done.stderr or "no result")[-200:]
    return row, done.stdout


def check(args):
    plugins = enabled_plugins()
    seen, problems = {}, []
    for arm, text in ARMS.items():
        row, raw = one(arm, "What is 2 + 2?", args.model, plugins)
        seen[arm] = row["plugins"], row["installed"]
        if row["error"]:
            problems.append(f"{arm}: {row['error']}")
        if text and json.dumps(text.read_text()[:60])[1:-1] not in raw.replace('\\"', '"'):
            problems.append(f"{arm}: the text of {text.name} did not reach the session")
        for name in set(OFF) & set(row["plugins"]):
            problems.append(f"{arm}: the {name} plugin is still on")
        print(f"{arm}: {len(row['plugins'])} plugins, {len(row['installed'])} skills, ${row['cost']:.3f}")
    if len({json.dumps(v) for v in seen.values()}) > 1:
        problems.append("the arms do not have the same plugins and skills")
    if not seen["default"][1]:
        problems.append("no skills loaded")
    left_out = [p["id"] for p in load(HERE / "prompts.jsonl") if p["accept"] and not set(p["accept"]) & set(seen["default"][1])]
    print(f"Tasks with no fitting skill installed: {', '.join(left_out) or 'none'}")
    if len(left_out) > 4:
        problems.append("too many tasks would be left out")
    print("\n".join(problems) or "OK: the arms differ only in how they route.")
    return bool(problems)


def load(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def run(args):
    plugins = enabled_plugins()
    rows = [r for r in load(args.out) if not r["error"]]
    if any(r["model"] != args.model for r in rows):
        sys.exit(f"{args.out} holds another model's runs. Use a different --out.")
    done = {(r["arm"], r["id"], r["run"]) for r in rows}
    jobs = [(a, p, n) for a in ARMS for p in load(HERE / "prompts.jsonl") for n in range(args.runs)
            if (a, p["id"], n) not in done]
    random.Random(0).shuffle(jobs)  # mix the arms, so a slow or odd hour hits them all
    spent = 0.0
    with open(args.out, "a") as f, ThreadPoolExecutor(args.jobs) as pool:
        for start in range(0, len(jobs), args.jobs):
            if spent >= args.max_usd:
                print(f"Stopped at ${spent:.2f}. Run the same command to carry on.")
                return 2
            batch = jobs[start:start + args.jobs]
            for (arm, p, n), (row, _) in zip(batch, pool.map(lambda j: one(j[0], j[1]["prompt"], args.model, plugins), batch)):
                spent += row["cost"]
                f.write(json.dumps({"arm": arm, "id": p["id"], "run": n, "model": args.model, **row}) + "\n")
            f.flush()
            print(f"\r{start + len(batch)}/{len(jobs)} runs, ${spent:.2f}", end="", flush=True)
    print()
    return 0


def interval(diffs):
    """95% bootstrap interval. Resamples prompts, not runs, because runs of one prompt are not independent."""
    rng = random.Random(0)
    means = sorted(sum(rng.choices(diffs, k=len(diffs))) / len(diffs) for _ in range(5000))
    return means[125], means[4874]


def report(args):
    prompts = {p["id"]: p for p in load(HERE / "prompts.jsonl")}
    raw = load(args.out)
    rows = [r for r in raw if not r["error"]]
    if not rows:
        sys.exit(f"No finished runs in {args.out}.")
    installed = set(rows[0]["installed"])
    hit, first, wrong = (defaultdict(lambda: defaultdict(list)) for _ in range(3))
    skipped = set()
    for r in rows:
        accept = set(prompts[r["id"]]["accept"])
        if accept and not accept & installed:
            skipped.add(r["id"])
            continue
        hit[r["arm"]][r["id"]].append(bool(accept & set(r["skills"])) if accept else bool(r["skills"]))
        if accept:
            first[r["arm"]][r["id"]].append(bool(r["skills"]) and r["skills"][0] in accept)
            wrong[r["arm"]][r["id"]].append(bool(r["skills"]) and not accept & set(r["skills"]))
    # Only prompts every arm has finished, so a stopped run cannot tilt the comparison.
    ids = set.intersection(*(set(hit[a]) for a in ARMS))
    tasks = sorted(i for i in ids if prompts[i]["accept"])
    quick = sorted(ids - set(tasks))
    if not tasks or not quick:
        sys.exit("Not every arm has finished a task and a quick question yet.")

    def rate(table, arm, i):
        return sum(table[arm][i]) / len(table[arm][i])

    def mean(table, arm, which):
        return sum(rate(table, arm, i) for i in which) / len(which)

    print(f"{rows[0]['model']}, {len(tasks)} tasks and {len(quick)} quick questions, {len(rows)} runs, "
          f"${sum(r['cost'] for r in raw):.2f}\n")
    print("| Arm | Right skill | Right skill first | Only wrong skills | Skill on a quick question |\n|---|---|---|---|---|")
    for a in ARMS:
        cells = mean(hit, a, tasks), mean(first, a, tasks), mean(wrong, a, tasks), mean(hit, a, quick)
        print(f"| {a} | " + " | ".join(f"{c:.0%}" for c in cells) + " |")
    print("\n| Right skill | Difference | 95% interval |\n|---|---|---|")
    for a, b in (("router", "default"), ("router", "nudge"), ("nudge", "default")):
        diffs = [rate(hit, a, i) - rate(hit, b, i) for i in tasks]
        low, high = interval(diffs)
        print(f"| {a} vs {b} | {100 * sum(diffs) / len(diffs):+.0f} points | {100 * low:+.0f} to {100 * high:+.0f} |")
    if skipped:
        print(f"\nLeft out, no fitting skill installed: {', '.join(sorted(skipped))}")
    if len(raw) > len(rows):
        print(f"\nFailed runs left out: {len(raw) - len(rows)}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=["check", "run", "report", "guard"])
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--max-usd", type=float, default=15)
    ap.add_argument("--out", type=Path, default=HERE / "results.jsonl")
    a = ap.parse_args()
    sys.exit({"check": check, "run": run, "report": report, "guard": lambda _: guard()}[a.do](a))
