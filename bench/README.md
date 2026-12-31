# Does the skill router beat Claude Code's own routing?

**Status: not run yet.** The method, prompts and pass rule below were fixed before any result.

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

`run` stops at the spending limit, and the same command carries on from there. A full run is 504 sessions.

## How it is scored

- **40 tasks**, worded without naming a fitting skill. A test checks this. Several skills can be right for one task, so the router gets no credit for preferring one of them.
- **16 quick questions** that need no skill. Some share a word with a skill, such as "What does SQL stand for?".
- **3 runs each**, in mixed order. Intervals are bootstrapped over prompts, not runs.
- **Only skills can load.** A hook blocks every other tool. Personal hooks, personal skills and `CLAUDE.md` are left out.

## Limits

- The prompts were written by Claude, which had read the routes. Prompts from real sessions would be a fairer test.
- It measures whether the right skill loads, not whether the work gets better.
- Sixteen quick questions can only catch a large rise in needless loading.
- It tests the first request of a session. The router's effect may fade in long ones.
