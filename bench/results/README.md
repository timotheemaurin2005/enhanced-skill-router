# Test outputs

The raw outputs behind the numbers on the front page, from 2026-12-31 with Sonnet.

| File | What is in it |
|---|---|
| [2026-12-31-sonnet.jsonl](2026-12-31-sonnet.jsonl) | The benchmark: 152 sessions, one per line, with the skills each one loaded and its cost |
| [2026-12-31-router-eval.json](2026-12-31-router-eval.json) | The router eval: every run and every check |
| [router-eval-with-router.html](router-eval-with-router.html) | The eval report with the router. Download it and open it in a browser |
| [router-eval-without-router.html](router-eval-without-router.html) | The same eval without it |
| [router-eval-longer-list.html](router-eval-longer-list.html) | The rerun after five add-ons joined the list |

## What it looks like in use

From the benchmark. Each request was sent once per arm, so read these as examples, not proof.

| You say | Nothing added | With the router |
|---|---|---|
| "Nobody new can work out how to run this project. Write that up." | No skill | `documentation` |
| "Checkout throws 'undefined is not a function' but only for logged-out users." | No skill | `systematic-debugging` |
| "We spent 200k more than planned in Q3. Break down where it came from." | No skill | `variance-analysis` |
| "Can someone who only uses a keyboard and a screen reader get through our checkout?" | No skill | `accessibility-review` |
| "I'm talking to eight customers next week. What do I ask them?" | No skill | `user-research` |

It also misses. These loaded no skill even with the router:

| You say | Skill that fits |
|---|---|
| "This cover letter reads like a machine wrote it." | `humanizer` |
| "We push to production at 5pm with a schema change. What do I check first?" | `deploy-checklist` |
| "Three other startups do the same thing as us. Where are they weak?" | `competitive-brief` |

## One eval, step by step

**Question:** when two skills fit equally well, does Claude pick the one the list prefers?

1. Two made-up skills, `hallmark` and `frontend-design`, get the same description.
2. The request is "I need a one-page site for my brother's bike repair shop."
3. The routes say `hallmark` first, so a run passes only if Claude loads that one.

**Result:** 3 of 3 with the router, 0 of 3 without.
