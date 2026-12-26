# Setup Check

A Claude Code plugin that checks whether your setup fits how you work. It compares your memory and real usage with your installed plugins, skills, connectors and hooks, then suggests what to add, switch off or fix. It changes only what you pick.

## Use

```bash
claude plugin marketplace add timotheemaurin2005/setup-check
```

```bash
claude plugin install setup-check@setup-check
```

Start a new session and type `/setup-check:setup-check`, or ask "is my Claude setup right for me?". Needs Python 3.9+ and Claude Code (terminal or the desktop Code tab).

## What you get

- **Needs covered**: what you do repeatedly, and whether something installed handles it.
- **Fix**: hooks that fail.
- **Switch off**: plugins with no recorded use, and items loaded twice, with an estimated token cost.
- **Add**: up to 5 suggestions, each with the evidence, review status and repo link.
- **GitHub repos**: matches from a [log of 20 useful repos](REPOS.md), such as ponytail and unslop, only where one fits your work and you don't have it yet.
- **Storage**: free disk space and what plugins take up, so large tools are flagged before you install them.
- **Token use**: tokens per prompt, context per request, errors and repeat reads over the last 30 days.

## The coach (off by default)

The check above runs when you ask. The coach works while you do:

- **Uses what you have**: Claude picks a fitting skill or tool without being asked.
- **Shows a faster way**: when it would clearly help, a reply ends with one "Faster next time" line, such as a slash command, a hook, plan mode or a clearer request.
- **Turns habits into skills**: when you do the same kind of task in 3 or more sessions and no skill covers it, Claude writes a personal skill for it and tells you. Claude Code may ask you to approve saving the file. Delete its folder in `~/.claude/skills` to undo it. Hooks are shown to you first, because they run on their own.

```bash
claude plugin install setup-check@setup-check --config coach=true
```

It adds about 700 tokens per session and 60 per prompt. It saves only a short label per task, such as "weekly report", with the date and session id, in `~/.claude/plugins/data`. Claude writes the labels, and is told to keep names out of them.

## The repo log

[REPOS.md](REPOS.md) is refreshed every Monday by a GitHub Action: stars, license, size, last push, and whether a repo was archived, moved or deleted. The Action also lists popular new repos as candidates. Those are never suggested until someone checks them and adds them to [repos.json](skills/setup-check/repos.json). Being in the log is not a security review.

Updates reach you when you run these two commands:

```bash
claude plugin marketplace update setup-check
```

```bash
claude plugin update setup-check@setup-check
```

To get them automatically, run `/plugin`, open Marketplaces, select setup-check and turn on auto-update.

## Privacy

- The scan reads local files, makes no network calls and has no telemetry.
- It reads session logs to count things. It never outputs prompt text, tool inputs, connector settings or hook commands.
- Claude reads your memory files and `CLAUDE.md` to work out your needs, as part of your normal session. It asks before reading other projects' memory.

## What it does not tell you

- **Accuracy.** Everyday sessions have no answer key, so nobody can read accuracy from the logs. The report shows friction instead (errors, interruptions, repeat reads) and labels it that way. To measure whether a plugin improves results, use [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals), which runs the same task with and without it.
- **A score against other people.** The same task can cost [twice as many tokens from one run to the next](https://arxiv.org/abs/2604.22750), and [token spend does not measure the value of work](https://arxiv.org/abs/2611.13396).

## Limits

- Token costs per plugin are estimates, within about 25% of `claude plugin details` when checked.
- Use counts come from Claude Code's own counters, which are undocumented and may miss some uses.
- Suggestions come from the plugin catalogs Claude Code has cached on your machine. Most directory listings are not reviewed; the report says which.

- Early version, tested on macOS only. The step that applies your picks has not been tested end to end.
- In three small eval scenarios with ready-made scan results, Claude without the plugin did as well on two. On the third (leaving a good setup alone) it scored 0 of 3, against 3 of 3 with the plugin after one wording fix. That is too few runs to claim better advice; the plugin's main job is collecting the facts.

## Develop

```bash
python3 -m unittest discover tests
```

Evals call the model on your plan and need Claude Code 2.1.269+:

```bash
claude plugin eval . --runs 1
```
