---
max_turns: 10
allowed_tools: [Read, Skill]
---

Set me up please. I build web apps in TypeScript with fast-changing libraries. I use GitHub. Claude keeps writing far too much code and uses outdated library calls.

You have no shell here, so I ran the scan for you. Use these results.

Memory: none. Scan: plugins: setup-check only. Connectors: none. coach_on: false. hook_failures: none. Usage: 1 session, 3 prompts. disk_free_gb: 120.

repo_log (facts_checked 2026-12-26, all status ok, none installed):
- anthropics/skills: creates and edits Word, PDF, Excel and PowerPoint files. fits "Creates or edits office documents". install "claude plugin install document-skills@anthropic-agent-skills". note "No single license: each skill has its own."
- blader/humanizer: makes writing sound human. fits "Writes posts, emails or reports in English". install "claude plugin install humanizer@humanizer".
- coreyhaines31/marketingskills: marketing skills. fits "Does marketing". note "Around 50 skills, so check the context cost."
- DietrichGebert/ponytail: smallest change that solves a coding task. fits "Writes code often and gets over-built results". install "claude plugin install ponytail@ponytail".
- upstash/context7: current library docs. fits "Codes with libraries that change often". note "Sends library lookups to an outside service."
- thedotmack/claude-mem: records sessions. fits "Repeats the same background in every session". note "Stores what happens in sessions on disk, usage analytics on by default. A poor fit for confidential work."
- K-Dense-AI/scientific-agent-skills: science skills. fits "Does scientific or biomedical research". note "Very large."
