"""Run: python3 -m unittest discover tests   (made-up data only)"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCAN = Path(__file__).parents[1] / "skills/setup-check/scripts/scan.py"
sys.path.insert(0, str(SCAN.parent))
import scan  # noqa: E402

SECRET, PROMPT = "sk-planted-secret", "planted prompt text"
CONNECTOR = "11111111-2222-3333-4444-555555555555"


class ScanTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cfg, self.project = Path(tmp.name) / "cfg", Path(tmp.name) / "my app"
        self.cfg.mkdir()
        self.project.mkdir()

    def write(self, name, data):
        path = self.cfg / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data if isinstance(data, str) else json.dumps(data))

    def run_scan(self, *args):
        env = {**os.environ, "CLAUDE_CONFIG_DIR": str(self.cfg)}
        done = subprocess.run([sys.executable, str(SCAN), "--project", str(self.project), *args],
                              env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn(SECRET, done.stdout)
        self.assertNotIn(PROMPT, done.stdout)
        return json.loads(done.stdout)

    def log(self, *records, age_days=0):
        stamp = (datetime.now(timezone.utc) - timedelta(days=age_days)).isoformat().replace("+00:00", "Z")
        lines = [r if isinstance(r, str) else json.dumps({"timestamp": stamp, "sessionId": "s", "uuid": str(i), **r})
                 for i, r in enumerate(records)]
        self.write("projects/p/s.jsonl", "\n".join(lines))

    def test_empty_config_is_unknown_not_zero(self):
        out = self.run_scan()
        self.assertIsNone(out["setup"]["plugins"])
        self.assertIsNone(out["usage"])
        self.assertIsNone(self.run_scan("search", "email")["results"])

    def test_usage_counts(self):
        def reply(request, *content, output=10):
            return {"type": "assistant", "requestId": request, "message": {
                "content": list(content), "usage": {"input_tokens": 1, "cache_read_input_tokens": 99,
                                                    "output_tokens": output}}}

        def tool(id, name, **args):
            return {"type": "tool_use", "id": id, "name": name, "input": args}

        def result(id, text="", bad=False):
            return {"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": id, "is_error": bad, "content": text}]}}

        self.log(
            {"type": "user", "message": {"content": PROMPT}},
            {"type": "user", "isMeta": True, "message": {"content": PROMPT}},
            {"type": "user", "origin": {"kind": "task-notification"}, "message": {"content": PROMPT}},
            "{broken json", "[]", "7",
            reply("r1", tool("t1", "Read", file_path="/x")),
            reply("r1", tool("t2", "Bash", command=SECRET), output=20),  # same request, later line
            result("t2", SECRET, bad=True),
            reply("r2", tool("t3", "Read", file_path="/x")),             # repeat
            reply("r2", tool("t7", "Read", file_path="/a.png")),
            reply("r2", tool("t8", "Read", file_path="/a.png")),         # screenshots get remade: not counted
            reply("r2", tool("t4", "Edit", file_path="/x")),
            reply("r2", tool("t5", "Read", file_path="/x")),             # after an edit: fine
            result("t4", "The user doesn't want to proceed", bad=True),
            reply("r2", tool("t6", f"mcp__{CONNECTOR}__send", body=SECRET)),
            {"type": "attachment", "attachment": {"type": "mcp_instructions_delta", "blocks": [
                f'## {CONNECTOR}\nThis connector is named "Mail", whatever']}},
            {"type": "attachment", "attachment": {"type": "hook_non_blocking_error", "hookName": "PreToolUse:Bash",
                                                  "command": SECRET}},
            {"type": "user", "message": {"content": [{"type": "text", "text": "[Request interrupted by user]"}]}},
        )
        use = self.run_scan()["usage"]
        hook = use["friction"].pop("hook_failures")["PreToolUse:Bash"]
        self.assertEqual((hook["count"], hook["last"]), (1, use["to"]))
        self.assertEqual((use["prompts"], use["model_requests"]), (1, 2))
        self.assertEqual(use["tokens"], {"fresh_input": 2, "cache_write": 0, "cache_read": 198, "output": 30})
        self.assertEqual(use["connector_calls"], {"Mail": 1})
        self.assertEqual(use["friction"], {
            "tool_calls": 8, "tool_errors": 1, "tool_errors_by_tool": {"Bash": 1}, "denied_by_user": 1,
            "interrupted_by_user": 1, "repeat_reads_of_unchanged_files": 1})

    def test_old_records_are_outside_the_window(self):
        self.log({"type": "assistant", "requestId": "r", "message": {}}, age_days=40)
        self.assertIsNone(self.run_scan()["usage"])
        self.assertEqual(self.run_scan("--days", "60")["usage"]["model_requests"], 1)

    def test_setup_lists_names_only(self):
        self.write("settings.json", {"enabledPlugins": {"a@m": True},
                                     "hooks": {"Stop": [{"hooks": [{"type": "command", "command": SECRET}]}]}})
        self.write("plugins/installed_plugins.json", {"plugins": {
            "a@m": [{"installPath": str(self.cfg / "a")}], "b@m": []}})
        self.write("a/skills/notes/SKILL.md", "---\nname: notes\ndescription: >\n  abcdefg\n  h\nmodel: x\n---\nbody")
        self.write("skills/notes/SKILL.md", "no frontmatter")
        self.write("plugins/synced/acct/x/.claude-plugin/plugin.json", {"name": "design"})
        self.write(".claude.json", {"pluginUsage": {"a@m": {"usageCount": 0, "lastUsedAt": 1},
                                                    "design@inline": {"usageCount": 3, "lastUsedAt": 86400000}},
                                    "mcpServers": {"db": {"env": {"KEY": SECRET}}}})
        setup = self.run_scan()["setup"]
        a, b = setup["plugins"]
        self.assertEqual((a["enabled"], a["uses"], a["last_used"], a["provides"]), (True, 0, None, ["notes"]))
        self.assertEqual(a["estimated_always_on_tokens"], 7)  # 5 + 15 characters, / 3
        self.assertFalse(b["enabled"])
        self.assertEqual([(p["name"], p["uses"]) for p in setup["plugins_from_claude_ai"]], [("design", 3)])
        self.assertEqual(setup["same_name_in_several_places"], {"notes": ["a@m", "user"]})
        self.assertEqual(setup["configured_connectors"], ["db"])
        self.assertEqual(setup["hooks_in_settings"], {"Stop": 1})
        self.assertFalse(self.run_scan()["coach_on"])
        self.write("settings.json", {"pluginConfigs": {"setup-check@setup-check": {"options": {"coach": True}}}})
        self.assertTrue(self.run_scan()["coach_on"])

    def test_memory_found_from_a_subfolder_with_a_space(self):
        slug = "".join(c if c.isascii() and c.isalnum() else "-" for c in str(self.project))
        self.write(f"projects/{slug}/memory/MEMORY.md", PROMPT)
        self.write("projects/other/memory/MEMORY.md", PROMPT)
        self.project = self.project / "src"
        self.project.mkdir()
        memory = self.run_scan()["memory"]
        self.assertEqual([Path(p).name for p in memory["this_project"]], ["MEMORY.md"])
        self.assertEqual(memory["other_projects_with_memory"], 1)

    def test_search_ranks_reviewed_first_and_labels_the_rest(self):
        market = self.cfg / "market"
        self.write("plugins/known_marketplaces.json", {"m": {"installLocation": str(market)}})
        self.write("market/.claude-plugin/marketplace.json", {"plugins": [
            {"name": "mailer", "description": "Email triage", "source": {"url": "https://github.com/a/b.git"}}]})
        self.write("plugins/plugin-directory-cache-v2.json", {"listings": [
            {"name": "email", "summary": "Email tools", "checks": {"review": {"state": "none"}}},
            {"name": "Mailer", "summary": "Email duplicate"},
            {"name": "other", "summary": "Unrelated"}]})
        results = self.run_scan("search", "email")["results"]
        self.assertEqual([r["name"] for r in results], ["mailer", "email"])
        self.assertEqual(results[0]["install_id"], "mailer@m")
        self.assertEqual(results[0]["repo"], "https://github.com/a/b")
        self.assertEqual(results[1]["review"], "not reviewed")

    def test_repo_log_marks_what_is_installed(self):
        self.write("skills/unslop/SKILL.md", "---\ndescription: x\n---\n")
        self.write("plugins/installed_plugins.json", {"plugins": {"ponytail@ponytail": []}})
        self.write("plugins/cache/ponytail/ponytail/big", "x" * 2_000_000)
        out = self.run_scan()
        have = {r["repo"]: r["installed_as"] for r in out["repo_log"]["repos"]}
        self.assertEqual(have["heydamir/unslop"], ["unslop (user skill)"])
        self.assertEqual(have["DietrichGebert/ponytail"], ["ponytail@ponytail"])
        self.assertEqual(have["obra/superpowers"], [])
        self.assertEqual(out["storage"]["largest_plugin_folders_mb"], {"plugins/cache/ponytail/ponytail": 2.0})
        self.assertGreater(out["storage"]["disk_free_gb"], 0)

    def test_context_use(self):
        def reply(request, context, *content, **extra):
            return {"type": "assistant", "requestId": request, "message": {
                "content": list(content), "usage": {"cache_read_input_tokens": context, "output_tokens": 1}}, **extra}

        def read(id):
            return {"type": "tool_use", "id": id, "name": "Read", "input": {"file_path": "/x"}}

        def result(id, size):
            return {"type": "user", "message": {"content": [
                {"type": "tool_result", "tool_use_id": id, "content": [{"type": "text", "text": "x" * size}]}]}}

        self.log(reply("r1", 100, read("a")), result("a", 48_000), reply("r2", 300, read("b")), result("b", 4_000),
                 reply("side", 9_999, isSidechain=True),  # a subagent has its own context
                 {"type": "system", "subtype": "compact_boundary",
                  "compactMetadata": {"trigger": "auto", "preTokens": 300, "postTokens": 50}},
                 reply("r3", 100))
        self.assertEqual(self.run_scan()["usage"]["context_use"], {
            "median_tokens_at_first_request": 100, "percent_of_context_read_that_was_there_at_the_start": 60,
            "median_fullest_point_per_session": 300, "fullest_point": 300,
            "auto_compactions": 1, "tokens_dropped_by_compaction": 250,
            "estimated_tool_result_tokens": 13_000, "estimated_tool_result_tokens_by_tool": {"Read": 13_000},
            "tool_results_over_10k_tokens": {"Read": 1}, "estimated_tokens_in_repeat_reads": 1_000})

    def test_context_report_is_shortened(self):
        text = """## Context Usage
**Tokens:** 65.9k / 400k (16%)
### Estimated usage by category
| Category | Tokens | Percentage |
|----------|--------|------------|
| Skills | 10k | 2.5% |
### MCP Tools
| Tool | Server | Tokens |
|------|--------|--------|
| mcp__a__x | mail | 153 |
| mcp__a__y | mail | 1.2k |
### Memory Files
| Type | Path | Tokens |
|------|------|--------|
| User | /u/CLAUDE.md | 8.1k |"""
        self.assertEqual(scan.parse_context(text), {
            "loaded_at_start": 65_900, "window": 400_000, "categories": {"Skills": 10_000},
            "connector_tools_if_all_loaded": {"mail": 1_353}, "memory_files": {"/u/CLAUDE.md": 8_100}})
        self.assertIsNone(scan.parse_context("Unknown command"))


if __name__ == "__main__":
    unittest.main()
