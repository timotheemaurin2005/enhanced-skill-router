# Skill router

Tells Claude which skill fits which job, so you can just describe what you want. It reads one file, [routes.md](routes.md), into each new session. It makes no network calls and stores nothing.

```bash
claude plugin install skill-router@setup-check
```

Needs this repo as a source first: see [Install](../../README.md#install).

- **Cost:** about 1,700 tokens per session.
- **Missing skills are fine:** Claude skips any you haven't installed.
- **Change it:** ask Claude to "make my own copy of the skill router and change the routes". Edits to the installed copy are lost when it updates.
