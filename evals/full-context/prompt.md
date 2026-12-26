---
max_turns: 20
allowed_tools: [Read, Glob, Grep, Skill, Bash]
---

Why do my Claude Code sessions keep losing track of things? Just give me the report, don't change anything.

My Claude Code settings folder is `claude-config` in this folder, not the usual place. Put `CLAUDE_CONFIG_DIR="$PWD/claude-config"` in front of any command that reads my setup.
