# Setup Check

A Claude Code plugin that tells you whether your setup fits how you work, and how to improve it.

It compares your memory and real usage with the plugins, skills, connectors and hooks you have installed. You get a one-minute answer in plain words: is it good, and what are the 3 most useful changes, if any? It changes only what you say yes to.

## Start in two minutes

You need [Claude Code](https://code.claude.com/docs/en/overview) 2.1.220 or later (terminal or the desktop Code tab) and Python 3.9 or later. Run `claude --version` to check, and `claude update` to update.

```bash
claude plugin marketplace add timotheemaurin2005/setup-check
```

```bash
claude plugin install setup-check@setup-check
```

Start a new session. **New to Claude Code?** Type this. It looks at what you have, asks 3 short questions, and suggests a few add-ons. It installs only what you say yes to.

```
/setup-check:start
```

**Already using it?** Check your setup with:

```
/setup-check:setup-check
```

You can also just ask "is my Claude setup right for me?". The [user guide](GUIDE.md) explains the report and every option.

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
| `scripts/refresh_repos.py` | The refresh every Monday and Thursday, run by GitHub Actions |

To suggest a repo for the log, open an issue saying what it does and who it helps.

MIT license.
