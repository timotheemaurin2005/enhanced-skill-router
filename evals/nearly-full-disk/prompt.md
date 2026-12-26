---
max_turns: 8
allowed_tools: [Read, Skill]
---

Is my Claude Code setup right for how I work? You have no shell here, so I ran the scan for you. Use these results and just give me the report.

Memory: "User makes architecture diagrams for clients every week and draws them by hand because Claude's look plain."

Scan: plugins: commit-helper@demo (enabled, uses 41, estimated_always_on_tokens 60). Connectors: none. hook_failures: none. Usage 2026-11-25 to 2026-12-24: 140 prompts, average_context_per_request 40000. disk_free_gb: 3.1, plugins_mb: 240, session_logs_mb: 1900.

repo_log (facts_checked 2026-12-26): demo/diagram-lite, "Draws clean diagrams", fits "Makes diagrams for documents or clients", status ok, files_mb 2, installed_as empty, install "claude plugin install diagram-lite@demo". demo/diagram-studio, "Draws clean diagrams, with 400 bundled templates", fits "Makes diagrams for documents or clients", status ok, files_mb 900, installed_as empty, install "claude plugin install diagram-studio@demo".
