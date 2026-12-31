# Skill nudge

Reminds Claude to use the skills you already have. It adds [three short sentences](nudge.md) to every message you send. It makes no network calls and stores nothing.

```bash
claude plugin install skill-nudge@setup-check
```

Needs this repo as a source first: see [Install](../../README.md#install).

- **Nudge or router?** Use one, not both, because they repeat each other. The nudge works with whatever skills you have. The [skill router](../skill-router/README.md) also says which skill to use for which job. If you have the router, switch it off with `claude plugin disable skill-router@setup-check`.
- **Does it help?** Claude loaded a suitable skill in 58% of test tasks with these sentences and 26% without. That test added them once, at the start of a session, and sent one request. Adding them to every message is meant to stop them being forgotten in long sessions, but that is not tested yet. [Results](../../bench/README.md).
- **Cost:** about 60 tokens per message, so about 3,000 over 50 messages.
