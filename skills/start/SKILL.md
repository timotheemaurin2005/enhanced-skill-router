---
name: start
description: Guided first-time setup of Claude Code. Looks at what is installed, asks 3 short questions about what the user does, then proposes a small set of add-ons and installs only what they approve. Use when the user wants to get started, set up Claude, or asks what to install for their kind of work.
---

# Guided setup

For someone who does not follow AI. Go through the steps in order. Say little: each message under 200 words, in plain words. Explain "add-on" once as "an extra you install to give Claude more abilities".

`<check>` is the folder `../setup-check` next to this skill's base directory. Before step 1, read `<check>/SKILL.md`: its rules on data, private files, plain words and evidence apply here too. Its report does not: this skill replaces it.

## 1. Look

Run `python3 "<check>/scripts/scan.py"` and read the memory files it lists for this project. If the user already gave you scan results, use those. Tell the user in one sentence what you found.

## 2. Ask

Ask these 3 questions together, then stop and wait. Use the question tool if you have one, with 3 or 4 everyday choices each, and always let them answer in their own words.

1. What do you do most, or want to do, with Claude?
2. Which apps or files does that involve, and is any of it confidential?
3. What takes too long or annoys you today?

Ask nothing beyond these three. Skip a question that their message or memory already answers. If all are answered, go to step 3. Propose and install nothing in the same message as the questions.

## 3. Propose

Offer one numbered list of at most 5 items. Fewer is better: every add-on takes up some of what Claude can keep in mind. Each item is one or two sentences: what it will do for them, which of their answers it serves, and any catch.

**The core**, each only when it is not already there and its condition holds:
- **Remember my answers**: save what they told you to Claude's memory, so later advice fits. For everyone.
- **Documents**: the `anthropics/skills` entry in the log. If they work with Word, PDF, Excel or PowerPoint files, and no document skills are installed or visible in this session.
- **The skill router**: tells Claude which skill fits which job, so they can just describe what they want. If the other items add skills, or they already have several, and it is not installed. It takes up a little room in every session.
- **The coach**: names the saved instructions that fit when they send a message, and offers to save tasks they repeat. For everyone who will use Claude weekly, if `coach_on` is false. It stores a short generic label per task, such as "weekly report", with the date and conversation id, on this computer only. It never stores messages.
- **The safety check**: SkillSpector, by NVIDIA, checks an add-on for dangerous instructions before they install it. For everyone, if `skill-inspector` is not installed. Name the catch: it needs a small separate program, can be slow, and sometimes warns about harmless add-ons. Run `command -v uv` first: if `uv` is missing, say they need it and link https://docs.astral.sh/uv/getting-started/installation/. If this would be the sixth item, leave it off the list and mention it in one sentence below.

**From the library**, for needs the core does not cover: at most 3, chosen with the rules in step 2 of `<check>/SKILL.md` (`repo_log` first, then `scan.py search`). Each must serve something they said. Name any catch in `note`, and say when an item is not reviewed. For an app they use, such as email or a calendar, tell them where to connect it: they sign in themselves.

If they mention confidential work, leave out anything that sends or records their content.

If they ask for the author's whole setup, do not list it all. Tell them to paste `bash ~/.claude/plugins/marketplaces/setup-check/install.sh` in a terminal and pick one or two groups from its menu.

If nothing fits, say so and offer only the core. End with: "Say yes to all, or give me the numbers you want. I won't install anything until you do."

## 4. Install what they approved

Only the approved numbers, one at a time:
- An add-on: run its exact `install` commands from the log, or `claude plugin install <install_id>`.
- The skill router: `claude plugin install skill-router@setup-check`.
- The coach: `claude plugin install setup-check@setup-check --config coach=true`.
- The safety check: `uv tool install --python 3.13 skillspector`, then `claude plugin install skillspector@setup-check`. Without `uv`, skip both and say what is missing. Check with `skillspector --version`.
- Their answers: save a short note to memory. No passwords, client names or private details.

Then run `claude plugin list` and check that each one is there. If one fails, say so plainly, carry on with the others, and do not try another source.

## 5. Start

Finish with three short lines:
- **Done**: what was added, and that "undo" or "switch off NAME" to you reverses it.
- **Next**: close this conversation and open a new one, because add-ons load at the start.
- **Try this**: one message they can paste, built from their first answer, that uses something you just added.

To undo: `claude plugin disable <name>`, or `claude plugin uninstall <name>` if they want it gone.
