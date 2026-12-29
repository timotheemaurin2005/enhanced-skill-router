# Setup Check

A Claude Code plugin that tells you whether your setup fits how you work, and how to improve it.

It compares your memory and real usage with the plugins, skills, connectors and hooks you have installed. You get a one-minute answer in plain words: is it good, and what are the 3 most useful changes, if any? It changes only what you say yes to.

## Install

**You need:** [Claude Code](https://code.claude.com/docs/en/overview) 2.1.220 or later, and Python 3.9 or later.

**1. Open a terminal** (on a Mac, the Terminal app) and check both versions. If Claude Code is older, run `claude update`.

```bash
claude --version
```

```bash
python3 --version
```

**2. Add this repo as a source.**

```bash
claude plugin marketplace add timotheemaurin2005/setup-check
```

**3. Install the plugin.**

```bash
claude plugin install setup-check@setup-check
```

**4. Check that it is there.** You should see `setup-check@setup-check` with the status `enabled`.

```bash
claude plugin list
```

**5. Start a new Claude Code session**, in the terminal or the desktop app's Code tab. Plugins load at the start, so a session that was already open won't have it.

## Use it

Type one of these in Claude Code, not in the plain terminal:

| Type this | When |
|---|---|
| `/setup-check:start` | You are new. It asks 3 short questions, then suggests a few add-ons |
| `/setup-check:setup-check` | You already use Claude Code and want your setup checked |

It installs or changes only what you say yes to. The [user guide](GUIDE.md) explains the report and every option. For a real example, see [my own setup](MY-SETUP.md): the plugins, skills, agents and hooks I use, with install commands.

**Optional: turn on the coach**, which names a fitting skill while you work. Then start a new session.

```bash
claude plugin install setup-check@setup-check --config coach=true
```

## Update, switch off or remove

| To | Run |
|---|---|
| Update | `claude plugin marketplace update setup-check`, then `claude plugin update setup-check@setup-check` |
| Switch off | `claude plugin disable setup-check@setup-check` |
| Switch on again | `claude plugin enable setup-check@setup-check` |
| Remove | `claude plugin uninstall setup-check@setup-check` |

Start a new session afterwards. If something doesn't work, see [If something goes wrong](GUIDE.md#if-something-goes-wrong).

## What it does

| | What you get |
|---|---|
| **Guided setup** | 3 questions, then a small core set plus up to 3 add-ons that match your answers |
| **Fit** | What you do repeatedly, and whether something you have covers it |
| **Fix** | Hooks that fail |
| **Switch off** | Plugins with no recorded use, and items loaded twice, with their token cost |
| **Add** | Up to 5 suggestions with the evidence, including matches from a [log of 20 GitHub repos](REPOS.md) |
| **Context** | What fills your context window before and during sessions, and what to trim |
| **Storage** | A warning when disk space is short or a suggested tool is large |
| **Coach** (optional) | In the terminal, suggests a fitting skill while you type. When you send a prompt, Claude names the skill that fits and uses it, points out faster ways, and offers to turn repeated tasks into skills |

## Privacy

- The scan runs on your computer and has no telemetry. It makes no network calls itself. To see what fills your context, it asks Claude Code for `/context`, which does not call the model.
- It reads session logs to count things. It never outputs prompt text, tool inputs, connector settings or hook commands.
- Claude reads your memory files and `CLAUDE.md` as part of your normal session. It asks before reading other projects' memory, and is told never to open settings files, because they can hold keys.
- The coach stores a short label per task, such as "weekly report", with the date and session id. It does not store prompts. Suggestions while you type are matched on your computer: the draft is never saved or sent, and only skill names and use counts are kept.

## Limits

- **It does not measure accuracy.** Everyday sessions have no answer key. It reports errors, interruptions and repeat reads instead. To test whether a plugin improves results, use [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals).
- **It gives no score against other people.** The same task can cost [twice as many tokens from one run to the next](https://arxiv.org/abs/2604.22750), and [token spend does not measure the value of work](https://arxiv.org/abs/2611.13396).
- **It shows how big things are, not whether Claude needed them.** Sizes inside sessions are rough estimates.
- **Suggestions vary between runs**, and thin memory gives thin advice.
- **A listing is not a security review.** The report says which plugins are not reviewed.
- **Counters can miss some uses.** They are Claude Code's own and undocumented.
- **Early version, used on macOS only.** The unit tests also pass on Linux. Windows is untested. Installing one add-on and switching it off again was tested once from start to finish, in a throwaway setup.
- **No proof yet that it beats asking Claude directly.** In a small test, Claude without the plugin did as well on 2 of 3 scenarios. The plugin passes its safety scenarios. Its plain-word report has been tested on made-up users, not yet on real beginners. See the [eval results](evals/RESULTS.md).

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

## Develop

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
| `MY-SETUP.md` | The author's own setup, as an example. Written by hand |
| `scripts/refresh_repos.py` | The refresh every Monday and Thursday, run by GitHub Actions |

To suggest a repo for the log, open an issue saying what it does and who it helps.

MIT license.
