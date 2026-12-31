"""Run: python3 -m unittest discover tests   (reads the repo's own files, no network)"""
import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
PAGE = (ROOT / "MY-SETUP.md").read_text()
ROUTES = set(re.findall(r"[\w-]+", (ROOT / "plugins/skill-router/routes.md").read_text()))
ROWS = re.findall(r"^\| `([\w-]+)@([\w-]+)` \| .*? \| ([^|]+) \|$", PAGE, re.M)


class SetupTest(unittest.TestCase):
    def test_every_listed_skill_has_a_route(self):
        app = re.search(r"depending on your plan: (.*?)\. The router", PAGE).group(1)
        skills = {s for *_, cell in ROWS if cell != "None" for s in cell.split(", ")} | set(app.split(", "))
        self.assertGreater(len(skills), 130)
        self.assertEqual(sorted(skills - ROUTES), [])

    def test_page_menu_and_source_list_agree(self):
        script = (ROOT / "install.sh").read_text()
        listed = {f"{name}@{source}" for name, source, _ in ROWS}
        self.assertEqual(listed, set(re.findall(r"[\w-]+@(?:setup-check|claude-plugins-official|knowledge-work-plugins)", script)))
        market = {p["name"] for p in json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"]}
        # The nudge replaces the router, so the menu, which installs the router, leaves it out.
        self.assertEqual(market - {"skill-nudge"}, {name for name, source, _ in ROWS if source == "setup-check"})
        self.assertEqual(int(re.search(r"Everything  (\d+) add-ons", script).group(1)), len(ROWS) - 2)

    def test_nudge_hook_prints_the_tested_text(self):
        plugin = ROOT / "plugins/skill-nudge"
        hook = json.loads((plugin / "hooks/hooks.json").read_text())["hooks"]["UserPromptSubmit"][0]["hooks"][0]
        out = subprocess.run(["sh", "-c", hook["command"]], capture_output=True, text=True, env={"PATH": "/usr/bin:/bin", "CLAUDE_PLUGIN_ROOT": str(plugin)})
        self.assertEqual(out.stdout, (ROOT / "bench/nudge.md").read_text())

    def test_wrong_group_installs_nothing(self):
        run = subprocess.run(["bash", str(ROOT / "install.sh"), "nonsense"], capture_output=True, text=True,
                             env={"PATH": f"{ROOT / 'tests' / 'fake-bin'}:/usr/bin:/bin"})
        self.assertEqual(run.returncode, 1)
        self.assertNotIn("Installing", run.stdout)


if __name__ == "__main__":
    unittest.main()
