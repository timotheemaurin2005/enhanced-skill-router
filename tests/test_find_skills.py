"""Run: python3 -m unittest discover tests   (fake answers, no network)"""
import sys
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parents[1] / "scripts"))
import find_skills as fs  # noqa: E402

TODAY = date(2027, 1, 2)
PAGE = "| `old@setup-check` | [Old](https://github.com/Me/Old): x | a, b |\n| `tool@claude-plugins-official` | y | None |\n"


def repo(path, raw=False):
    name = path.removeprefix("repos/")
    return None if name == "x/gone" else {"full_name": "new/name" if name == "x/moved" else name, "archived": False, "default_branch": "main", "description": "d",
                                          "pushed_at": "2026-12-30T00:00:00Z", "license": None, "stargazers_count": 10 if name == "x/small" else 5000}


class FindSkillsTest(unittest.TestCase):
    def test_sources_are_read(self):
        cell = r'\"source\":\"a/b\",\"skillId\":\"s\",\"name\":\"s\",\"installs\":'
        self.assertEqual(fs.read_skills_sh(cell + "5," + cell + "9"), {"a/b": 9})
        self.assertEqual(fs.read_awesome("Link,Active\nhttps://github.com/a/b.git,TRUE\nhttps://github.com/c/d/tree/main/x,TRUE\nhttps://github.com/e/f,FALSE\nhttps://x.com,TRUE\n"), {"a/b", "c/d"})

    def test_only_new_and_good_projects_are_shown(self):
        plugin = {"name": "nice", "source": {"url": "https://github.com/x/small.git"}, "description": "i"}
        listed = {"name": "tool", "source": {"url": "https://github.com/x/tool.git"}}
        with mock.patch.object(fs, "gh", repo):
            out = fs.find(PAGE, {"x/seen"}, {"me/old": 1, "x/seen": 1, "x/big": 7, "x/gone": 1, "x/moved": 1, "x/mine": 1}, {"x/big", "x/small"}, [plugin, plugin, listed], TODAY, {"X/Mine"})
        self.assertEqual(list(out["new"]), ["x/big", "x/small"])  # small: only because Anthropic lists it
        self.assertEqual(out["new"]["x/small"]["from"], ["awesome-claude-code", "Anthropic"])

    def test_missing_and_extra_skills(self):
        paths = ["skills/a/SKILL.md", "skills/c/SKILL.md", "tests/z/SKILL.md", "commands/go.md"]
        self.assertEqual(fs.skill_problems(paths, "", ["a", "b", "go"], False), (["b"], ["c"]))
        self.assertEqual(fs.skill_problems(paths, "", ["a"], True), ([], []))
        self.assertEqual(fs.skill_problems(["SKILL.md"], "", ["any"], True), ([], []))


if __name__ == "__main__":
    unittest.main()
