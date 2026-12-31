"""Run: python3 -m unittest discover tests   (a stand-in for claude, no network, no cost)"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
BENCH = ROOT / "bench/router_bench.py"
PROMPTS = [json.loads(line) for line in (ROOT / "bench/prompts.jsonl").read_text().splitlines()]
# Finds the right skill only when the routes are present, and answers quick questions without one.
FAKE = r'''#!%s
import json, sys
if sys.argv[1] == "plugin":
    print(json.dumps([{"id": "a@x", "enabled": True}, {"id": "skill-router@setup-check", "enabled": True}, {"id": "skill-nudge@setup-check", "enabled": True}, {"id": "off@x", "enabled": False}]))
    sys.exit()
s = json.loads(sys.argv[sys.argv.index("--settings") + 1])
assert s["enabledPlugins"] == {"a@x": True, "skill-router@setup-check": False, "skill-nudge@setup-check": False}
start = s["hooks"].get("SessionStart")
text = open(start[0]["hooks"][0]["command"].split('"')[1]).read() if start else ""
want = json.load(open(%r)).get(sys.argv[2], [])
print(json.dumps({"type": "system", "subtype": "hook_response", "output": text}))
print(json.dumps({"type": "system", "subtype": "init", "skills": %r, "plugins": [{"name": "a"}]}))
if want and "DESIGN." in text:
    print(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "x:" + want[0]}}]}}))
print(json.dumps({"type": "result", "subtype": "error_max_turns", "is_error": True, "total_cost_usd": 0.01}))
'''


class RouterBenchTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        (self.dir / "want.json").write_text(json.dumps({p["prompt"]: p["accept"] for p in PROMPTS}))
        skills = sorted({s for p in PROMPTS for s in p["accept"]} - {"aso"})
        (self.dir / "claude").write_text(FAKE % (sys.executable, str(self.dir / "want.json"), skills))
        (self.dir / "claude").chmod(0o755)

    def bench(self, *args):
        return subprocess.run([sys.executable, str(BENCH), *args, "--out", str(self.dir / "r.jsonl")], capture_output=True,
                              text=True, env={**os.environ, "PATH": f"{self.dir}:{os.environ['PATH']}"})

    def test_check_run_resume_and_report(self):
        self.assertIn("OK:", self.bench("check").stdout)
        self.assertEqual(self.bench("run", "--runs", "1", "--max-usd", "0.5").returncode, 2)
        self.assertEqual(self.bench("run", "--runs", "1").returncode, 0)
        self.assertEqual(len((self.dir / "r.jsonl").read_text().splitlines()), 3 * len(PROMPTS))
        out = self.bench("report").stdout
        self.assertIn("| router | 100% | 100% | 0% | 0% |", out)
        self.assertIn("| default | 0% | 0% | 0% | 0% |", out)
        self.assertIn("| router vs nudge | +100 points | +100 to +100 |", out)
        self.assertIn("no fitting skill installed: aso", out)

    def test_only_skills_can_run(self):
        for tool, blocked in (("Bash", True), ("mcp__mail__send", True), ("Skill", False)):
            out = subprocess.run([sys.executable, str(BENCH), "guard"], input=json.dumps({"tool_name": tool}),
                                 capture_output=True, text=True).stdout
            self.assertEqual('"deny"' in out, blocked, tool)

    def test_prompts_are_fair(self):
        known = set(re.findall(r"[\w-]+", (ROOT / "MY-SETUP.md").read_text() + (ROOT / "plugins/skill-router/routes.md").read_text()))
        self.assertEqual(len({p["id"] for p in PROMPTS}), len(PROMPTS))
        for p in PROMPTS:
            self.assertEqual(set(p["accept"]) - known, set(), p["id"])
            for skill in p["accept"]:
                self.assertNotRegex(p["prompt"].lower(), rf"\b{re.escape(skill)}\b", p["id"])

    def test_published_numbers_match_the_raw_results(self):
        out = subprocess.run([sys.executable, str(BENCH), "report", "--out", str(ROOT / "bench/results/2026-12-31-sonnet.jsonl")],
                             capture_output=True, text=True, check=True).stdout
        page = (ROOT / "bench/README.md").read_text()
        for line in re.findall(r"^\| (?:default|nudge|router).*%.*|^\| \w+ vs .*", out, re.M):
            self.assertIn(line, page)
        rates = {a: re.search(rf"^\| {a} \| (\d+%)", out, re.M)[1] for a in ("default", "nudge", "router")}
        for name in ("README.md", "evals/RESULTS.md"):
            self.assertIn("| {default} | {nudge} | {router} |".format(**rates), (ROOT / name).read_text())
        runs = json.loads((ROOT / "bench/results/2026-12-31-router-eval.json").read_text())
        first = {arm: sum(r["passed"] for n, rs in d["scenarios"].items() if n.startswith("picks") for r in rs) for arm, d in runs.items()}
        self.assertIn(f"{first['router']} of 9 runs, against {first['no router']} of 9", (ROOT / "README.md").read_text())


if __name__ == "__main__":
    unittest.main()
