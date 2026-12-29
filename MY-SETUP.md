# My setup

The plugins, skills, agents and hooks I use with Claude Code, checked on 2026-12-29. It is one person's setup, not a recommended bundle.

**Don't install all of it.** Each skill adds a description to every session, and several of these overlap. Run `/setup-check:start` to get a short list for your own work, or pick one or two from here.

## How to copy something from this list

1. Find its table below and run the **Add the source** command, once per table.
2. Run the install command, with the plugin's name in place of `NAME`.
3. Check it with `claude plugin list`.
4. Start a new Claude Code session, because plugins load at the start.
5. Type `/` to see the new skills, or just describe your task.

To undo: `claude plugin disable NAME@SOURCE` switches it off, and `claude plugin uninstall NAME@SOURCE` removes it. `claude plugin list` shows the full name.

Every install command on this page was run on macOS on 2026-12-29. That shows they install, not that they are safe or right for you. These are other people's projects: read their pages first.

## Plugins

### Coding, from Anthropic's official catalog

Add the source:

```bash
claude plugin marketplace add anthropics/claude-plugins-official
```

Install:

```bash
claude plugin install NAME@claude-plugins-official
```

| NAME | What it does | Skills and commands |
|---|---|---|
| `code-review` | Reviews a pull request | code-review |
| `pr-review-toolkit` | Reviews with six agents | review-pr |
| `commit-commands` | Commits, pushes and opens pull requests | commit, commit-push-pr, clean_gone |
| `skill-creator` | Builds and tests skills | skill-creator |
| `frontend-design` | Distinctive web design | frontend-design |
| `claude-code-setup` | Suggests hooks, skills and agents for a project | claude-automation-recommender |
| `agent-sdk-dev` | Starts and checks Agent SDK apps | new-sdk-app |
| `playwright` | Controls a browser for testing. Needs Node.js | None, it adds browser tools |
| `superpowers` | A full method for bigger builds. The original also loads a guide at every start, which my copy leaves out | brainstorming, writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, systematic-debugging, using-git-worktrees, requesting-code-review, receiving-code-review, verification-before-completion, finishing-a-development-branch, writing-skills, diagnosing-superpowers, using-superpowers |
| `mattpocock-skills` | Short skills for planning, building and reviewing | ask-matt, code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-me, grill-with-docs, grilling, handoff, implement, implement-spec, improve-codebase-architecture, pr, prototype, research, retro, setup-matt-pocock-skills, tdd, teach, to-questionnaire, to-spec, to-tickets, triage, wait-what, wayfinder, wizard, writing-for-agents |

The skill names come from my copies, so the current version may differ slightly.

### Office and business work, from Anthropic

Add the source:

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
```

Install:

```bash
claude plugin install NAME@knowledge-work-plugins
```

| NAME | Skills |
|---|---|
| `engineering` | architecture, code-review, debug, deploy-checklist, documentation, incident-response, standup, system-design, tech-debt, testing-strategy |
| `data` | analyze, build-dashboard, create-viz, data-context-extractor, data-visualization, explore-data, sql-queries, statistical-analysis, validate-data, write-query |
| `design` | accessibility-review, design-critique, design-handoff, design-system, research-synthesis, user-research, ux-copy |
| `finance` | audit-support, close-management, financial-statements, journal-entry, journal-entry-prep, reconciliation, sox-testing, variance-analysis |
| `marketing` | brand-review, campaign-plan, competitive-brief, content-creation, draft-content, email-sequence, performance-report, seo-audit |
| `productivity` | memory-management, start, task-management, update |
| `cowork-plugin-management` | cowork-plugin-customizer, create-cowork-plugin |

### Single tools

Run both commands for the one you want.

| Tool | What it does | Commands |
|---|---|---|
| [ponytail](https://github.com/DietrichGebert/ponytail) | Smallest change that solves a coding task: ponytail, ponytail-review, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help. My copy also has ponytail-task-to-pr | `claude plugin marketplace add DietrichGebert/ponytail`<br>`claude plugin install ponytail@ponytail` |
| [unslop](https://github.com/heydamir/unslop) | Makes screens look designed, not generated | `claude plugin marketplace add heydamir/unslop`<br>`claude plugin install unslop@heydamir` |
| [obsidian](https://github.com/obsidianmd/obsidian-skills) | Works with Obsidian notes: defuddle, json-canvas, knap, obsidian-bases, obsidian-cli, obsidian-headless, obsidian-markdown | `claude plugin marketplace add obsidianmd/obsidian-skills`<br>`claude plugin install obsidian@obsidian-skills` |
| [humanizer](https://github.com/blader/humanizer) | Makes stiff text read naturally | `claude plugin marketplace add blader/humanizer`<br>`claude plugin install humanizer@humanizer` |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | Draws diagrams | `claude plugin marketplace add cathrynlavery/diagram-design`<br>`claude plugin install diagram-design@diagram-design` |
| setup-check | This plugin: checks a setup, and guides a first one | See the [README](README.md#install) |

### Tools to install from their own page

I use my own repackaged copies of most of these, in bundles called `core-kit`, `design-kit` and `everyday-kit` that are not published. Follow each project's instructions instead.

| Tool | What it does |
|---|---|
| [hallmark](https://github.com/Nutlope/hallmark) | Builds new pages that look designed |
| [impeccable](https://github.com/pbakaus/impeccable) | Critiques, polishes and animates existing pages |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searches styles, palettes, fonts and UX rules |
| [taste](https://github.com/senlindesign/taste-skill) | Explains the design choices behind a website |
| [astryx](https://github.com/meta/astryx) | Builds with Meta's React components |
| [21st.dev](https://github.com/21st-dev/magic-mcp) | Finds ready-made React components |
| [hairline](https://github.com/lucasmarkes/hairline) | Interactive line drawings: hairline-create, hairline-adopt |
| [graphify](https://github.com/Graphify-Labs/graphify) | Maps a project so Claude can question it |
| [i-have-adhd](https://github.com/ayghri/i-have-adhd) | Next action first, in short numbered steps |
| [agent-reach](https://github.com/Panniantong/Agent-Reach) | Reads Reddit, YouTube, X and other sites |

I also have `copywriting` and `motionsites-web-builder`. I have no record of where they came from, so there is no link. `skill-router` is my own and is not published.

### Skills that come with the Claude app

Nothing to install, though what you see depends on your plan and app: docs, docx, pdf, pptx, xlsx, google-workspace, deep-research, learn, morning, explain-usage, import-memory, consolidate-memory, built-in-browser, chrome-browser, computer-use, skill-creator, setup-claude, iphone-widget-builder, android-widget-builder.

## Agents

An agent is a helper Claude hands a job to.

| Agent | What it does | Comes with |
|---|---|---|
| code-reviewer | Checks code against the project's rules | `pr-review-toolkit` |
| code-simplifier | Makes code simpler without changing what it does | `pr-review-toolkit` |
| comment-analyzer | Checks that comments are true and useful | `pr-review-toolkit` |
| pr-test-analyzer | Looks for missing tests | `pr-review-toolkit` |
| silent-failure-hunter | Finds errors that get hidden | `pr-review-toolkit` |
| type-design-analyzer | Reviews how data types are designed | `pr-review-toolkit` |
| agent-sdk-verifier-py, agent-sdk-verifier-ts | Check Agent SDK apps | `agent-sdk-dev` |

I also have four agents of my own, each tied to one private project.

## Hooks

A hook is an action that runs by itself at a fixed moment.

| Hook | When it runs | What it does | Where it is from |
|---|---|---|---|
| Coach | Session start, each prompt, end of each reply | Names a skill that fits, and offers to save repeated tasks | This plugin, [off by default](GUIDE.md#turn-on-the-coach) |
| Suggestions while typing | As you type, terminal only | Shows a fitting skill in the menu | This plugin, on with the coach |
| Ponytail | Session start and while you work | Keeps code changes small, and shows cost and tests | `ponytail` |
| Skill router | Session start | Lists which skill fits which task | My own |
| Unslop for UI | First screen edit in a session | Reminds Claude to finish with unslop | My own |
| Handoff | Session start, end of each reply, before the context is shortened, session end | Saves a note so the next session can carry on | My own |
| Bash guard | Before a command, one project | Blocks commands that could send private files away | My own |
| No sending | One project | Stops Claude sending, answering or forwarding email | My own |
| Rule tests | After an edit, one project | Runs the project's tests | My own |
| CodeAgentSwarm | Throughout | Titles, status and notifications | The CodeAgentSwarm app |

My own hooks are not in this repo, because they point at folders on my computer. To make one, tell Claude Code what should happen and when, such as "before any commit, run the tests". Read the hook before you approve it, because it runs without asking.
