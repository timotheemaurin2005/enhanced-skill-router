# Enhanced Skill Router

**Claude Code has skills it often forgets to use. This tells it which one fits each job, and gives it a better set to pick from.** Free, and made for people who don't follow AI closely.

| | |
|---|---|
| **Skill router** | Describe what you want, and Claude picks the skill. It loaded a suitable one in 55% of test tasks, against 26% by default. [How that was tested](bench/README.md) |
| **Add-on menu** | 54 add-ons in 14 groups, such as coding, design, research, education and safety. Install only what you need |
| **Setup Check** | A one-minute check in plain words: does your setup fit how you work, and what are the 3 most useful changes, if any? |

Setup Check looks at your memory and real usage, not at a generic list. It changes only what you say yes to.

## Install

No coding needed. It takes about five minutes. The install is tested on a Mac. It should also work on Linux; Windows is untested.

**1. Get Claude Code.** Follow [Anthropic's page](https://code.claude.com/docs/en/overview) and sign in. Already have it? Go to step 2.

**2. Open the Terminal app.** On a Mac, press Command and Space, type `Terminal`, and press Enter.

**3. Paste this line and press Enter.** It adds Setup Check and the skill router to Claude Code. The commands say `setup-check`, the project's first name.

```bash
claude plugin marketplace add timotheemaurin2005/enhanced-skill-router && claude plugin install setup-check@setup-check && claude plugin install skill-router@setup-check
```

**4. Type `claude` and press Enter.** Claude Code opens in the same window.

**5. Type this and press Enter:**

```
/setup-check:start
```

It asks 3 short questions about what you do, suggests a few add-ons, and installs only the ones you say yes to. When it finishes, open a new session so they load.

Something didn't work? See [If something goes wrong](GUIDE.md#if-something-goes-wrong).

## Or get my whole setup

Do steps 1 to 3 above, then paste this instead:

```bash
bash ~/.claude/plugins/marketplaces/setup-check/install.sh
```

A menu asks what you want help with: coding, design, marketing, notes, data, writing, Claude itself, business, video or APIs. Type the numbers you want. When it finishes, open a new session and describe what you need in your own words.

With the skill router, you don't need to know any skill names. [Everything on the menu](MY-SETUP.md) is listed, with who made it.

**Pick one or two groups, not all of them.** Every add-on takes up some of what Claude can keep in mind. They are other people's projects and some run by themselves, so look at the list first.

## Why not just use Claude Code as it comes?

**How Claude finds a skill today.** Each session starts with the names and short descriptions of your skills. There is no search: Claude reads your request next to that list and decides whether to open one. Often it does the job itself and opens nothing. With many skills, some descriptions [get dropped to save room](https://code.claude.com/docs/en/skills), which makes a match less likely.

**What the skill router fixes.** At the start of each session it tells Claude to load a fitting skill without being asked, and which one to use for which job.

| In 152 real sessions | As it comes | Three-sentence reminder | Skill router |
|---|---|---|---|
| Loaded a suitable skill by itself | 26% | 58% | 55% |

The router doubles it. A short reminder does as well, so what the list adds is a say in *which* skill: Claude took its first choice in 9 of 9 runs, against 4 of 9 without it. For example, "Nobody new can work out how to run this project. Write that up." loaded nothing before, and the documentation skill with the router. These are small tests with one model, of which skill loads, not whether the work gets better. [Examples and raw outputs](bench/results/README.md), [method and limits](bench/README.md).

**And it gives the router more to pick from.** A good setup is a few parts that each do one job:

| Part | What it is for | Example from the menu |
|---|---|---|
| **Skills** | Know-how Claude opens when it needs it | `systematic-debugging` for a bug, `status-report` for a weekly update, `launch` for a release |
| **Plugins** | A bundle of skills and tools, installed in one go | Superpowers for big builds, HyperFrames for video |
| **Hooks** | Something that must happen every time | The skill router at each start. Your own could run the tests after each edit |
| **Agents** | A helper with one narrow job | `silent-failure-hunter` looks for errors that get hidden |
| **Connectors** | Access to another app | Postman for testing web APIs |

## Use it

Type one of these in Claude Code:

| Type this | When |
|---|---|
| `/setup-check:start` | You are new, or want help choosing |
| `/setup-check:setup-check` | You already use Claude Code and want your setup checked. Do this after adding things |

The [user guide](GUIDE.md) explains the report and every option.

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

These work for any add-on: use its name in place of the first `setup-check`. Start a new session afterwards. If something doesn't work, see [If something goes wrong](GUIDE.md#if-something-goes-wrong).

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
- **Needs** Claude Code 2.1.220 or later, and Python 3.9 or later.
- **Early version, used on macOS only.** The unit tests also pass on Linux. Windows is untested. Installing one add-on and switching it off again was tested once from start to finish, in a throwaway setup.
- **No proof yet that it beats asking Claude directly.** In a small test, Claude without the plugin did as well on 2 of 3 scenarios. The plugin passes its safety scenarios. Its plain-word report has been tested on made-up users, not yet on real beginners. See the [eval results](evals/RESULTS.md).

## More

- [User guide](GUIDE.md): the report and every option
- [Everything on the menu](MY-SETUP.md): 54 add-ons and who made them
- [Test results](evals/RESULTS.md) and [skill router benchmark](bench/README.md), with raw data
- [Working on it](CONTRIBUTING.md): tests, file list and project map

MIT license.
