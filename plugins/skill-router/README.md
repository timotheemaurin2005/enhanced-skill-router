# Skill router

Tells Claude which skill fits which job, so you can just describe what you want. It reads one file, [routes.md](routes.md), into each new session. It makes no network calls and stores nothing.

```bash
claude plugin install skill-router@setup-check
```

Needs this repo as a source first: see [Install](../../README.md#install).

- **Does it help?** Claude loaded a suitable skill in 55% of test tasks with it and 26% without. A three-sentence reminder reached 58%, so the list mainly decides *which* skill is used. [Results](../../bench/README.md).
- **Cost:** about 2,100 tokens per session.
- **Missing skills are fine:** Claude skips any you haven't installed.
- **Change it:** ask Claude to "make my own copy of the skill router and change the routes". Edits to the installed copy are lost when it updates.
