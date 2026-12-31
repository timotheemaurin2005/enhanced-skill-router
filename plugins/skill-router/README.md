# Enhanced Skill Router

Claude Code has skills it often forgets to use. This plugin tells Claude which skill fits which job, so you can describe what you want without remembering skill names.

It does not include any skills. It works with the ones you already have, and Claude skips any on the list that you haven't installed.

## Try it

Install the plugin, open a new session, and ask in your own words. Each example needs one of the skills named beside it.

| You type | Claude is told to use |
|---|---|
| "The login page crashes when the password is empty. Find out why and fix it." | `systematic-debugging`, else `diagnosing-bugs`, else `debug` |
| "Nobody new can work out how to run this project. Write that up." | `documentation` |
| "Build a landing page for my pottery class." | `hallmark`, else `frontend-design` |

Quick questions, such as "what does this error mean?", should not load a skill.

## Install

```bash
claude plugin marketplace add timotheemaurin2005/enhanced-skill-router && claude plugin install skill-router@setup-check
```

## What it does to your sessions

- **What it adds:** the plain text in [routes.md](https://github.com/timotheemaurin2005/enhanced-skill-router/blob/main/plugins/skill-router/routes.md), about 2,100 tokens. You can read all of it before you install.
- **When:** at the start of a new session, after `/clear`, and after a long conversation is shortened. A hook, which is a command Claude Code runs by itself, prints the file.
- **What changes:** Claude is asked to load a fitting skill without waiting for you to name it. Many of the skills on the list are made by other people. The list is the author's own choice, and nobody paid to be on it.
- **What stays the same:** your instructions and your project's own rules come first. The list tells Claude not to send, post, publish or pay for anything without your yes.

## Does it help?

In a small test, Claude loaded a suitable skill in 55% of tasks with the router and 26% without. A three-sentence reminder reached 58%, so the list mainly decides *which* skill is used, not how often. The test used one model, one run per task and an earlier, shorter list. It did not measure whether the work got better. [Method and raw results](https://github.com/timotheemaurin2005/enhanced-skill-router/tree/main/bench).

## Privacy

The plugin collects, stores and sends nothing. It makes no network calls and does not read your files or conversations. Its only action is to print its own text file into your session, which Claude then processes like the rest of your conversation. Skills that Claude loads have their own behaviour and privacy terms.

## If something goes wrong

- **Claude doesn't pick a skill:** check that a fitting one is installed, then open a new session. You can always name a skill yourself.
- **Claude picks the wrong one:** say which you prefer. To change the list for good, ask Claude to "make my own copy of the skill router and change the routes". Edits to the installed copy are lost when it updates.
- **You want it off:** run `claude plugin disable skill-router@setup-check`, or `claude plugin uninstall skill-router@setup-check` to remove it.
- **Still stuck, or found a security problem:** [open an issue](https://github.com/timotheemaurin2005/enhanced-skill-router/issues). Leave out private details, because issues are public.

MIT license.
