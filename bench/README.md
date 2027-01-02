# Does the skill router beat Claude Code's own routing?

**Short answer: it clearly beats having nothing, but not a three-sentence reminder.** Run on 2026-12-31 with Sonnet: 31 tasks and 12 quick questions, one run each.

| Arm | Right skill | Right skill first | Only wrong skills | Skill on a quick question |
|---|---|---|---|---|
| default | 26% | 26% | 0% | 0% |
| nudge | 58% | 58% | 0% | 0% |
| router | 55% | 55% | 3% | 0% |

| Right skill | Difference | 95% interval |
|---|---|---|
| router vs default | +29 points | +10 to +48 |
| router vs nudge | -3 points | -13 to +6 |
| nudge vs default | +32 points | +13 to +52 |

| Rule, fixed before the run | Result |
|---|---|
| 1. At least 10 points better than `nudge`, interval above zero | **Failed.** The list did no better than the reminder at getting a suitable skill loaded |
| 2. At most 5 points more needless loading than `default` | **Passed** on the finished questions. None in either |

**What the list does add:** a say in *which* skill. When two skills fit equally well, Claude took the router's first choice in 9 of 9 runs, against 4 of 9 without it. See the [router eval](router-eval/README.md). The reminder was not part of that test.

**Why the router stays as it is for now:** rule 1 says to replace the list with the reminder. The author kept the list because it carries their choice of skill for each job. It cost about 1,650 tokens per session, against about 60 for the reminder.

**The list has grown since.** The benchmark used the 945-word version. Video, product, operations, sales and API routes were added afterwards, then research, education, social posting and safety ones, which makes it 1,393 words, about 2,500 tokens. The router eval was rerun and passed on the 1,163-word version, and has not been rerun since. The benchmark was not rerun.

## Check it yourself

[All outputs, with examples](results/README.md). Every session's result is in [2026-12-31-sonnet.jsonl](results/2026-12-31-sonnet.jsonl): the arm, the task, the skills loaded and the cost. This prints the tables above, free:

```bash
python3 bench/router_bench.py report --out bench/results/2026-12-31-sonnet.jsonl
```

The list of installed skills was the same in all sessions, so it is kept in the first row only.

**What differed from the plan:**
- **One run per task, not three,** because sessions cost about $0.10 each, not the $0.03 planned for. Chosen before any result.
- **152 of 168 sessions finished** before the $15 limit ($15.33). Tables use only tasks that all three arms finished. Even if every missing session had gone the router's way, rule 1 would still fail.
- **A fault was fixed first:** plugins synced from a claude.ai account did not load, which would have left out 26 of 40 tasks. The prompts, accepted skills, arms and pass rule did not change.
- **One task was left out,** `token-bill`, because its skill exists only in the Claude app.

## The question

By default Claude Code shows the model every skill's name and description, and the model decides. The router adds a hand-written list of which skill fits which job. A generic reminder to use skills might do just as well, so that is tested too.

| Arm | What the session gets |
|---|---|
| `default` | Skill names and descriptions only |
| `nudge` | The same, plus [three sentences](nudge.md) saying to load a skill when one fits. It names no skills |
| `router` | The same, plus [routes.md](../plugins/skill-router/routes.md) |

`router` against `default` shows whether the plugin helps. `router` against `nudge` shows whether the *list* helps, which is the part that has to be maintained.

## Pass rule

The router earns its place if both hold:

1. It picks a right skill at least 10 points more often than `nudge`, and the 95% interval stays above zero.
2. It loads a skill on a quick question at most 5 points more often than `default`.

If it fails the first, replace the list with the three sentences.

## Run it

It uses your own installed plugins, and your plan or API credit. `check` makes 3 short calls and confirms the arms differ only in routing.

```bash
python3 bench/router_bench.py check --model sonnet
python3 bench/router_bench.py run --model sonnet --max-usd 15
python3 bench/router_bench.py report
```

`run` stops at the spending limit, and the same command carries on from there. A full run is 504 sessions, about $50 with a large setup. Add `--runs 1` for a third of that.

## How it is scored

- **40 tasks**, worded without naming a fitting skill. A test checks this. Several skills can be right for one task, so the router gets no credit for preferring one of them.
- **16 quick questions** that need no skill. Some share a word with a skill, such as "What does SQL stand for?".
- **3 runs each** by default, in mixed order. Intervals are bootstrapped over prompts, not runs.
- **Only skills can load.** A hook blocks every other tool. Personal hooks, personal skills and `CLAUDE.md` are left out.

## Limits

- The prompts were written by Claude, which had read the routes. Prompts from real sessions would be a fairer test.
- It measures whether the right skill loads, not whether the work gets better.
- Sixteen quick questions can only catch a large rise in needless loading.
- It tests the first request of a session. The router's effect may fade in long ones.
