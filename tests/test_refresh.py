"""Run: python3 -m unittest discover tests   (fake GitHub answers, no network)"""
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
import refresh_repos as refresh  # noqa: E402

TODAY = date(2026, 12, 26)


def fake_api(**change):
    def api(path):
        if path.startswith("search/"):
            return {"items": [{"full_name": n, "stargazers_count": s, "license": lic} for n, s, lic in (
                ("A/B", 9, {"spdx_id": "MIT"}), ("new/tool", 8, {"spdx_id": "MIT"}), ("no/license", 7, None))]}
        if "/git/trees/" in path:
            return {"truncated": False, "tree": [{"size": 1_500_000}, {}]}
        if change.get("error"):
            raise HTTPError(path, change["error"], "x", {}, None)
        return {"full_name": "a/b", "archived": False, "pushed_at": "2026-12-01T00:00:00Z", "default_branch": "main",
                "stargazers_count": 5, "license": {"spdx_id": "MIT"}, **change}
    return api


class RefreshTest(unittest.TestCase):
    def status(self, **change):
        return refresh.facts("a/b", fake_api(**change), TODAY)["status"]

    def test_status(self):
        self.assertEqual(self.status(), "ok")
        self.assertEqual(self.status(archived=True), "archived")
        self.assertEqual(self.status(pushed_at="2026-01-01T00:00:00Z"), "stale")
        self.assertEqual(self.status(full_name="other/b"), "moved")
        self.assertEqual(self.status(error=404), "gone")

    def test_run_updates_facts_and_only_lists_new_repos(self):
        with tempfile.TemporaryDirectory() as tmp:
            log, page = Path(tmp) / "repos.json", Path(tmp) / "REPOS.md"
            log.write_text(json.dumps({"checked": None, "repos": [
                {"repo": "a/b", "what": "w", "fits": "f", "note": None}]}))
            before = log.read_text()
            with mock.patch.multiple(refresh, LOG=log, PAGE=page):
                with self.assertRaises(HTTPError):  # GitHub trouble must not damage the log
                    refresh.main(fake_api(error=500), TODAY)
                self.assertEqual(log.read_text(), before)
                refresh.main(fake_api(), TODAY)
            saved = json.loads(log.read_text())
            self.assertEqual([(r["repo"], r["stars"], r["files_mb"]) for r in saved["repos"]], [("a/b", 5, 1.5)])
            candidates = page.read_text().split("## Candidates")[1]
            self.assertIn("new/tool", candidates)
            self.assertNotIn("A/B", candidates)
            self.assertNotIn("no/license", candidates)


if __name__ == "__main__":
    unittest.main()
