# User guide

- [The words you will see](#the-words-you-will-see)
- [Set up for the first time](#set-up-for-the-first-time)
- [Run your first check](#run-your-first-check)
- [Read the report](#read-the-report)
- [Apply changes and undo them](#apply-changes-and-undo-them)
- [Use your context well](#use-your-context-well)
- [Turn on the coach](#turn-on-the-coach)
- [Use the repo log](#use-the-repo-log)
- [Update, switch off or remove](#update-switch-off-or-remove)
- [If something goes wrong](#if-something-goes-wrong)

## The words you will see

| Word | What it means | Example |
|---|---|---|
| **Prompt** | What you type to Claude | "Summarize this file" |
| **Memory** | Notes Claude keeps about you and your work | "Writes a sales report every Monday" |
| **Context** | Everything Claude can see at once. It has a size limit | Your chat, open files, tool results |
| **Token** | The unit that size and usage are counted in, about ¾ of a word | 1,000 tokens is about 750 words |
| **Skill** | Written instructions Claude loads when a task needs them | How to build a slide deck |
| **Slash command** | Something you type to start an action | `/clear` starts fresh |
| **Connector** | A link to another app, sometimes called an MCP server | Gmail, Figma |
| **Hook** | A command that runs by itself at a fixed moment | Check the code after every edit |
| **Plugin** | A package that can hold skills, hooks and connectors | Setup Check |
| **Agent** or subagent | A helper Claude sends off to do one part and report back | "Search these 50 files" |
| **Eval** | A repeatable test of how well Claude does a task | Same question, with and without a plugin |
| **Repo** | A project's folder on GitHub, where many plugins live | This one |

Which one do you need? **Know-how** you repeat: a skill. **Something that must happen every time**: a hook. **Access to another app**: a connector. **Proof that it helps**: an eval.

## Set up for the first time

Follow the [install steps](README.md#install), start a new session, and type `/setup-check:start`. Then:

1. **It looks** at what you already have.
2. **It asks 3 questions**: what you do most, which apps or files that involves and whether any of it is confidential, and what annoys you. Everyday words are fine.
3. **It suggests up to 5 things.** The core set is remembering your answers, tools for Word, PDF, Excel and PowerPoint files if you use them, the skill router, the coach, and a safety check for new add-ons. The rest comes from the [repo log](REPOS.md) and the plugin catalogs, only where it serves something you said.
4. **You choose.** Say yes to all, or give the numbers you want. Nothing is installed before that.
5. **You start.** Open a new session, because add-ons load at the start, and paste the first message it gives you.

Changed your mind? Say "undo" or "switch off NAME".

## Run your first check

1. Follow the [install steps](README.md#install), then start a new session.
2. Open the project you use most. The check reads that project's memory and `CLAUDE.md`.
3. Type `/setup-check:setup-check`.
4. Claude may ask to run two local Python commands. The first scans your setup. The second asks Claude Code what fills your context.

It usually takes about a minute and uses your plan like any other request. Once a month is enough, or after you install several things.

You can ask for one part only:

| Ask | You get |
|---|---|
| "Which plugins can I switch off?" | Unused items and what they cost |
| "What is filling my context?" | The context section |
| "Is there a good repo for making diagrams?" | A match from the repo log or plugin catalogs |
| "Report only, don't change anything" | The full report, with no changes |

**The advice is only as good as your memory.** If the report says it is thin, tell Claude what you do often, for example: "Remember that I write a sales report every Monday."

## Read the report

The report is short on purpose:

- **The answer**: one sentence on whether your setup suits what you do.
- **What to do**: up to 3 suggestions, most useful first. Each says why, and how to undo it. "Nothing to change" is a good result.
- **Also checked**: what was fine.
- **A question**: say yes and Claude does it for you. Nothing changes until you do.

Before saying yes to something new, check that the reason matches your work, and look for a warning such as "not reviewed".

### Ask for the details

Say "show me the details", or ask about one area. You then get the numbers behind the advice:

- **Needs**: what you do repeatedly. **Covered** means you have something for it and use it. **Covered but unused** means you have something but it has no recorded use, so try it before adding more. **Missing** means nothing you have does it.
- **Broken**: hooks that failed, and when they last did. An old date may mean it is already fixed.
- **Switch off**: items with no recorded use, and the tokens they add to every session. Small numbers are not worth much effort. Keep anything that protects you, even if it looks unused.
- **Context**: see [Use your context well](#use-your-context-well).
- **Token use**: totals for the last 30 days. Context that is read again costs much less than new input, so a large number there is not a problem by itself.

## Apply changes and undo them

Claude asks which items you want and changes only those. Plugin changes take effect in a new session.

| Change | How to undo it |
|---|---|
| Plugin switched off | `claude plugin enable NAME` |
| Plugin added | `claude plugin disable NAME` |
| Hook added | Ask Claude to remove it from your settings |
| Skill made by the coach | Delete its folder in `~/.claude/skills` |

Items that come from claude.ai are switched off in your claude.ai settings. You always sign in to connectors yourself.

## Use your context well

The context window is everything Claude can see at once: instructions, tools, files, command output and your conversation. When it gets nearly full, Claude Code summarizes older parts, which is called compaction, and details can get lost.

To look yourself, type `/context` in any session. Setup Check adds what `/context` cannot show: how your past sessions went.

| The report says | What to do |
|---|---|
| A lot is loaded before your first prompt | Shorten `CLAUDE.md`. Move rules you rarely need into a skill, which loads only when used. Switch off unused plugins. |
| Sessions were compacted often | Type `/clear` when you change topic. Within one topic, type `/compact` and say what to keep. |
| One tool fills most of it | Ask for less: "show only the failing tests", "list 20 emails, subject only". |
| Many results over 10,000 tokens | Ask Claude to use a subagent for wide searches, so only the answer comes back. |
| Unchanged files were read again | Usually a sign of a long session. Start a new one. |

Two things people often misread:

- **"Deferred" tools are not using space.** They load only when needed, so removing a connector saves little.
- **Large is not the same as useless.** The logs show how big something was, not whether Claude needed it.

## Turn on the coach

The coach is off by default. It works while you do, instead of waiting for you to ask.

```bash
claude plugin install setup-check@setup-check --config coach=true
```

Start a new session. From then on:

- **While you type** (terminal only), a fitting skill appears under your prompt. Press the down arrow to choose it, then Tab to add it after your words. Nothing is sent until you press Enter. If nothing clearly fits, nothing appears.
- When you send a prompt, Claude checks it against your skills and tools before starting. If one fits, it uses it and the reply opens with a line such as "**Using:** `pdf`, which reads and edits PDF files."
- If only you can do the faster thing, the reply opens with "**Tip:**" and the exact command. Claude carries on without waiting.
- If a faster way only becomes clear later, the reply ends with one line such as "**Faster next time:** type `/code-review` before you commit."
- When you have done the same kind of task in 3 or more sessions and no skill covers it, Claude offers to save it as a skill, and creates it only if you say yes. Claude Code may also ask you to approve saving the file. Read it once before you rely on it.
- If something should happen every time, such as a check after each edit, Claude shows you a hook and waits for your yes.

You may see a label such as `<!-- task: weekly report -->` at the end of a reply in the terminal. That is how tasks are counted.

**About suggestions while you type**

- They need a recent Claude Code in a terminal. They were tested on version 2.1.358. The desktop app does not show them yet, so there you get the "**Using:**" line after you press send.
- Your unfinished prompt stays in memory on your computer. It is not saved, logged or sent anywhere, and suggestions use no tokens.
- They match words, not meaning, so a skill with an unclear description can be missed. You can always type `/` and the first letters of a skill yourself.
- The plugin counts how often each skill is used, by name only, to choose between equal matches.

The coach adds about 700 tokens per session and 60 per prompt. To turn it off, run the same command with `coach=false`. The labels are in `~/.claude/plugins/data`, in the folder starting with `setup-check`. Delete the file there to start the count again.

## Use the repo log

[REPOS.md](REPOS.md) lists 20 GitHub repos, with what each does, who it fits, and any catch. The check suggests one only if it fits a need you have and you don't already have something for it.

A GitHub Action refreshes stars, license, size and last push every Monday and Thursday, and flags repos that were archived, moved, deleted or left inactive. It also lists popular repos nobody has checked yet. Those are never suggested.

Being in the log means its README was read, not that its code was checked for security. Plugins can run code on your computer, so look at a repo before you install it.

## Update, switch off or remove

Update with these two commands, then start a new session:

```bash
claude plugin marketplace update setup-check
```

```bash
claude plugin update setup-check@setup-check
```

To update automatically, run `/plugin` in a terminal session, open Marketplaces, select setup-check and turn on auto-update.

Switch it off:

```bash
claude plugin disable setup-check@setup-check
```

Remove it:

```bash
claude plugin uninstall setup-check@setup-check
```

## If something goes wrong

| Problem | Try |
|---|---|
| "failed to load", or "Unrecognized keys" | Your Claude Code is too old. Run `claude update`, then `claude --version`: you need 2.1.220 or later. If it still shows an old version, you may have two copies. `which -a claude` lists them. |
| Typing "check" does something else | Claude takes it as a question about your project. Type the full `/setup-check:setup-check`. |
| `/setup-check:setup-check` is not found | Start a new session. Then run `claude plugin list` and check that it is enabled. |
| "python3: command not found" | Install Python 3.9 or later. |
| "claude: command not found" | Claude Code is not installed yet, or the Terminal window was open before you installed it. Close it and open a new one. |
| The menu says `FAILED` next to a name | Usually a slow or dropped connection. Run the same line again: it skips what is already there. |
| "No such file" when you open the menu | Step 3 of the [install steps](README.md#install) has not run yet. Do that first. |
| Claude feels slower or forgets more after adding a lot | Type `/setup-check:setup-check` and ask what to switch off. |
| The report says "unknown" | Claude Code has not recorded that yet, or stores it differently in your version. It does not mean zero. |
| The context part is missing | Type `/context` in your session and ask Claude to explain it. |
| The desktop app shows more context than the report | The report measures the terminal version. The desktop app can load more tools. Type `/context` there. |
| The coach does nothing | Check that you started a new session after turning it on. It stays quiet for small tasks and questions. |
| A suggestion looks wrong | Say why. If it is about how you work, ask Claude to remember it, so the next check knows. |

Still stuck? [Open an issue](https://github.com/timotheemaurin2005/enhanced-skill-router/issues). Leave out private details: reports can mention your projects.
