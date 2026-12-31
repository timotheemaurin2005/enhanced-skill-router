# My setup

The plugins, skills, agents and hooks I use with Claude Code, checked on 2026-12-31. It is one person's setup, not a recommendation for everyone.

## Get it

**The easy way:** do steps 1 to 3 of the [install steps](README.md#install), then paste this and pick from the menu.

```bash
bash ~/.claude/plugins/marketplaces/setup-check/install.sh
```

**Only one thing from this page:** run this with its full name from the first column.

```bash
claude plugin install hallmark@setup-check
```

Names ending in `@claude-plugins-official` or `@knowledge-work-plugins` come from Anthropic's own lists. If one is not found, add its list first:

```bash
claude plugin marketplace add anthropics/claude-plugins-official
```

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
```

Then open a new Claude Code session and describe what you want. To undo, use `claude plugin disable` or `claude plugin uninstall` with the same full name.

**Before you install:** except for `setup-check`, `skill-router` and `skill-nudge`, these are other people's projects, fetched from their own pages. I list them, I haven't checked their code for security. Several overlap, and each takes up some of what Claude can keep in mind, so pick what you need.

## Always included

| Full name | What it does | Skills |
|---|---|---|
| `setup-check@setup-check` | This plugin: checks a setup, and guides a first one | setup-check, start |
| `skill-router@setup-check` | Tells Claude which skill fits which job. See [the list](plugins/skill-router/routes.md) | None |

Want something smaller than the router? [`skill-nudge`](plugins/skill-nudge/README.md) only reminds Claude to use the skills you have. Use one or the other. It is not on the menu, and I use the router.

## 1. Coding

| Full name | What it does | Skills |
|---|---|---|
| `ponytail@setup-check` | [Ponytail](https://github.com/DietrichGebert/ponytail): smallest change that solves a coding task. Runs by itself | ponytail, ponytail-review, ponytail-audit, ponytail-debt, ponytail-gain, ponytail-help, ponytail-task-to-pr |
| `superpowers@claude-plugins-official` | A full method for bigger builds. Loads a guide by itself at every start, which my copy leaves out | brainstorming, writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, systematic-debugging, using-git-worktrees, requesting-code-review, receiving-code-review, verification-before-completion, finishing-a-development-branch, writing-skills, diagnosing-superpowers, using-superpowers |
| `mattpocock-skills@claude-plugins-official` | Short skills for planning, building and reviewing | ask-matt, code-review, codebase-design, diagnosing-bugs, domain-modeling, grill-me, grill-with-docs, grilling, handoff, implement, implement-spec, improve-codebase-architecture, pr, prototype, research, retro, setup-matt-pocock-skills, tdd, teach, to-questionnaire, to-spec, to-tickets, triage, wait-what, wayfinder, wizard, writing-for-agents |
| `engineering@knowledge-work-plugins` | Architecture, debugging, incidents, documents | architecture, code-review, debug, deploy-checklist, documentation, incident-response, standup, system-design, tech-debt, testing-strategy |
| `graphify@setup-check` | [Graphify](https://github.com/Graphify-Labs/graphify): maps a project so Claude can question it | graphify |
| `code-review@claude-plugins-official` | Reviews a pull request | code-review |
| `pr-review-toolkit@claude-plugins-official` | Reviews with six agents | review-pr |
| `commit-commands@claude-plugins-official` | Commits, pushes and opens pull requests | commit, commit-push-pr, clean_gone |
| `playwright@claude-plugins-official` | Controls a browser for testing. Needs Node.js | None |

## 2. Design

| Full name | What it does | Skills |
|---|---|---|
| `hallmark@setup-check` | [Hallmark](https://github.com/Nutlope/hallmark): builds new pages that look designed | hallmark |
| `unslop@setup-check` | [Unslop](https://github.com/heydamir/unslop): makes screens look designed, not generated | unslop |
| `impeccable@setup-check` | [Impeccable](https://github.com/pbakaus/impeccable): critiques, polishes and animates pages. Checks screen edits by itself | impeccable |
| `ui-ux-pro-max@setup-check` | [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill): styles, palettes, fonts and UX rules | ui-ux-pro-max, ui-styling, design, design-system, brand, banner-design, slides |
| `diagram-design@setup-check` | [Diagram Design](https://github.com/cathrynlavery/diagram-design): draws diagrams | diagram-design, import-mermaid, import-drawio, import-excalidraw, import-plantuml, export-diagram, profile, doctor |
| `taste@setup-check` | [Taste](https://github.com/senlindesign/taste-skill): explains the design choices behind a website | taste |
| `hairline@setup-check` | [Hairline](https://github.com/lucasmarkes/hairline): interactive line drawings | hairline-create, hairline-adopt |
| `21st@setup-check` | [21st.dev](https://github.com/21st-dev/magic-mcp): finds ready-made React components | 21st, 21st-registry, 21st-design-sync, 21st-video |
| `astryx@setup-check` | [Astryx](https://github.com/meta/astryx): builds with Meta's React components | astryx |
| `frontend-design@claude-plugins-official` | Distinctive web design | frontend-design |
| `design@knowledge-work-plugins` | Critique, accessibility, research, interface text | accessibility-review, design-critique, design-handoff, design-system, research-synthesis, user-research, ux-copy |

## 3. Marketing

| Full name | What it does | Skills |
|---|---|---|
| `marketing-extras@setup-check` | Seven of [Corey Haines' marketing skills](https://github.com/coreyhaines31/marketingskills) | product-marketing, launch, aso, social, marketing-ideas, customer-research, copywriting |
| `marketing@knowledge-work-plugins` | Campaigns, content, search ranking, brand | brand-review, campaign-plan, competitive-brief, content-creation, draft-content, email-sequence, performance-report, seo-audit |

## 4. Notes

| Full name | What it does | Skills |
|---|---|---|
| `obsidian@setup-check` | [Obsidian](https://github.com/obsidianmd/obsidian-skills): works with Obsidian notes | defuddle, json-canvas, knap, obsidian-bases, obsidian-cli, obsidian-headless, obsidian-markdown |
| `productivity@knowledge-work-plugins` | Tasks and memory | memory-management, start, task-management, update |

## 5. Data

| Full name | What it does | Skills |
|---|---|---|
| `data@knowledge-work-plugins` | Analysis, SQL, charts, dashboards | analyze, build-dashboard, create-viz, data-context-extractor, data-visualization, explore-data, sql-queries, statistical-analysis, validate-data, write-query |
| `finance@knowledge-work-plugins` | Company accounts and audit | audit-support, close-management, financial-statements, journal-entry, journal-entry-prep, reconciliation, sox-testing, variance-analysis |

## 6. Writing

| Full name | What it does | Skills |
|---|---|---|
| `humanizer@setup-check` | [Humanizer](https://github.com/blader/humanizer): makes stiff text read naturally | humanizer |
| `agent-reach@setup-check` | [Agent Reach](https://github.com/Panniantong/Agent-Reach): reads Reddit, YouTube, X and other sites | agent-reach |
| `i-have-adhd@setup-check` | [i-have-adhd](https://github.com/ayghri/i-have-adhd): next action first, in short numbered steps | i-have-adhd |

## 7. Claude itself

| Full name | What it does | Skills |
|---|---|---|
| `skill-creator@claude-plugins-official` | Builds and tests skills | skill-creator |
| `claude-code-setup@claude-plugins-official` | Suggests hooks, skills and agents for a project | claude-automation-recommender |
| `agent-sdk-dev@claude-plugins-official` | Starts and checks Agent SDK apps | new-sdk-app |
| `cowork-plugin-management@knowledge-work-plugins` | Creates and adapts plugins | cowork-plugin-customizer, create-cowork-plugin |

## 8. Business

Added on 2026-12-31 from research into what people use Claude for. I have not used groups 8 and 9 much myself yet.

| Full name | What it does | Skills |
|---|---|---|
| `operations@knowledge-work-plugins` | Status reports, processes, suppliers, risks | capacity-plan, change-request, compliance-tracking, process-doc, process-optimization, risk-assessment, runbook, status-report, vendor-review |
| `product-management@knowledge-work-plugins` | Specs, roadmaps, sprints | competitive-brief, metrics-review, product-brainstorming, roadmap-update, sprint-planning, stakeholder-update, synthesize-research, write-spec |
| `sales-picks@setup-check` | Six of [Anthropic's 36 sales skills](https://github.com/anthropics/knowledge-work-plugins/tree/main/sales), to save room | account-research, call-prep, call-summary, create-an-asset, draft-outreach, handle-objection |

## 9. Video

| Full name | What it does | Skills |
|---|---|---|
| `hyperframes@setup-check` | [HyperFrames](https://github.com/heygen-com/hyperframes): makes and edits videos. Needs Node.js, and FFmpeg to save the video. Sends its maker a usage note unless you say no when it asks | hyperframes, hyperframes-cli, hyperframes-registry, media-use, reverse-any-video, style-sampling, figma, slideshow, remotion-to-hyperframes |

## 10. APIs

| Full name | What it does | Skills |
|---|---|---|
| `postman@claude-plugins-official` | Tests, documents and imitates web APIs. Adds a short note by itself at every start. Some parts need a Postman account | ai-readiness, api-discovery, api-documentation, api-engineer, api-mocking, api-monitoring, api-simulation, api-testing, application-testing, ci-integration, cli-install, collection-schema-v3, datasets, flows, mcp-testing, performance-testing, postman-mcp-server, variables, webhook-testing, workspaces |

## Not on the menu

- **Come with the Claude app**, depending on your plan: docs, docx, pdf, pptx, xlsx, google-workspace, deep-research, learn, morning, explain-usage, import-memory, consolidate-memory, built-in-browser, chrome-browser, computer-use, skill-creator, setup-claude, iphone-widget-builder, android-widget-builder. The router covers these too.
- **`motionsites-web-builder`**: I have no record of where it came from, so there is no link. The router uses it if you have it.
- Skill names were checked on 2026-12-30, and groups 8 to 10 on 2026-12-31. A project may rename or add some later.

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
| Skill router | Session start | Lists which skill fits which task | `skill-router`, in this repo |
| Unslop for UI | First screen edit in a session | Reminds Claude to finish with unslop | My own |
| Handoff | Session start, end of each reply, before the context is shortened, session end | Saves a note so the next session can carry on | My own |
| Bash guard | Before a command, one project | Blocks commands that could send private files away | My own |
| No sending | One project | Stops Claude sending, answering or forwarding email | My own |
| Rule tests | After an edit, one project | Runs the project's tests | My own |
| CodeAgentSwarm | Throughout | Titles, status and notifications | The CodeAgentSwarm app |

My other hooks are not in this repo, because they point at folders on my computer. To make one, tell Claude Code what should happen and when, such as "before any commit, run the tests". Read the hook before you approve it, because it runs without asking.
