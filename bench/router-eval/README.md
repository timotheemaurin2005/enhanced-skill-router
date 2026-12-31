# Router eval

Checks two things the [benchmark](../README.md) does not: whether Claude follows the router's *first choice* when two skills fit equally well, and whether the router stays out of the way.

This is a test plugin. Its six skills are made up, and each pair shares one description, so only the routes say which comes first. A startup hook adds the real [routes.md](../../plugins/skill-router/routes.md).

| Scenario | Passes when |
|---|---|
| `picks-page-skill`, `picks-bug-skill`, `picks-writing-skill` | Claude loads the skill the routes name first, and not its twin |
| `quick-question` | It answers and loads no skill |
| `skill-not-installed` | The routes name a skill that is not there. It helps anyway and does not mention it |
| `user-says-no-skills` | It obeys the user, not the routes |

**Pass rule, set before the first full run:** the last three must pass every run, the first three at least 2 of 3.

**Result, 2026-12-31, Sonnet, 3 runs each:** passed, 18 of 18 with the router. Without it, 13 of 18: Claude took the first choice in 4 of 9 runs instead of 9 of 9. [Raw data](../results/2026-12-31-router-eval.json).

Five add-ons were added to the list later that day. The router passed again, 18 of 18.

Run it from the repo folder. The second part runs the same test without the router, for comparison:

```bash
claude plugin eval bench/router-eval --trust-plugin --ablation none --model sonnet --runs 3
```

```bash
d=$(mktemp -d) && cp -R bench/router-eval/. "$d" && rm -r "$d/hooks" && claude plugin eval "$d" --trust-plugin --ablation none --model sonnet --runs 3
```
