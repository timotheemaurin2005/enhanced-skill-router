# Working on the Enhanced Skill Router

For people who want to change it. To use it, see the [README](README.md).

## Test it

```bash
python3 -m unittest discover tests
```

```bash
claude plugin test .
```

Evals call the model on your plan and need Claude Code 2.1.269 or later:

```bash
claude plugin eval . --runs 1 --scaffold --allow-tools Bash
```

| Path | What it is |
|---|---|
| `skills/setup-check/SKILL.md` | The instructions for the check |
| `skills/start/SKILL.md` | The instructions for the guided setup |
| `skills/setup-check/details.md` | The longer report, read only when asked for |
| `skills/setup-check/scripts/scan.py` | The local scan |
| `skills/setup-check/scripts/coach.py`, `hooks/` | The optional coach |
| `hooks/suggest.ts` | Suggestions while you type |
| `skills/setup-check/repos.json` | The repo log. Edit this one; `REPOS.md` is generated |
| `docs/graph/` | The project map. A snapshot: it does not update by itself |
| `MY-SETUP.md`, `install.sh` | The author's own setup, and the menu that installs it |
| `plugins/skill-router/routes.md` | Which skill fits which job. A test checks that every skill in `MY-SETUP.md` is here. After a change, raise `version` in its `plugin.json`, or people don't get the update |
| `bench/` | [Tests of the skill router](bench/README.md), with the raw results |
| `.claude-plugin/marketplace.json` | Where each add-on is fetched from |
| `scripts/refresh_repos.py` | The refresh every Monday and Thursday, run by GitHub Actions |
| `scripts/find_skills.py` | Finds projects that are new on skills.sh, awesome-claude-code and Anthropic's list, and checks that every skill in `MY-SETUP.md` still exists. Changes no repo file |

To suggest a repo for the log, open an issue saying what it does and who it helps.

## How it fits together

```mermaid
graph TD
  subgraph You type
    start["/setup-check:start<br>guided setup"]
    check["/setup-check:setup-check<br>the check"]
  end
  start -- follows its rules --> check
  start --> scan
  check --> scan["scan.py<br>looks at your setup"]
  check -- when asked for more --> details["details.md<br>longer report"]
  start --> log["REPOS.md<br>repo log"]
  check --> log
  job["GitHub job<br>Monday and Thursday"] --> refresh["refresh_repos.py"] --> log
  coach["coach.py<br>optional coach"] <--> scan
  suggest["suggest.ts<br>suggestions while typing"]
  evals["evals/<br>test scenarios"] -. test .-> start
  evals -. test .-> check
  evals -. test .-> coach
  tests["tests/"] -. test .-> scan
  tests -. test .-> suggest
```

This is the short version. The full map has 360 items and 709 links, made with [graphify](https://github.com/Graphify-Labs/graphify) on 2026-12-29:

![The full project map: coloured dots for each part, grouped by topic and joined by lines](docs/graph/graph.png)

- **Explore it:** download [graph.html](docs/graph/graph.html) (the download button is at the top right) and open it in a browser. You need to be online, because it loads its drawing library from the web.
- **Read it:** the [report](docs/graph/GRAPH_REPORT.md) lists the most connected parts and the groups. 18% of the links are the model's inference, marked `INFERRED`.
