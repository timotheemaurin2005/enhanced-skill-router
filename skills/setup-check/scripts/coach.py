#!/usr/bin/env python3
"""Hook for the optional coach: points Claude at better ways to do a task and counts tasks that repeat.

SessionStart gives Claude the rules and the repeated tasks, UserPromptSubmit a short reminder, and Stop records the
label Claude put at the end of its reply. Only labels, dates and session ids are stored, never prompts. No network.
"""
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

LABEL = re.compile(r"<!--\s*task:\s*(.+?)\s*-->")
OFTEN = 3

RULES = """Setup Check coach is on. The user asked for this. It must never delay or replace the task itself.
1. Before you start a task, check your skills, agents, connectors and commands. If one clearly fits, use it without being asked, and open your first message with one line: "**Using:** NAME, which ..." in plain words. If the better route is one only the user can take (a slash command, plan mode, a new session, a clearer request), open with one line instead: "**Tip:** ..." naming the exact command or wording. Then carry on with the task, never wait for an answer to the tip. Say what a term means the first time you use it. No line when nothing clearly fits.
2. When the task is done, if you learned of a clearly faster or better way that you did not name at the start (a skill, slash command, hook, connector, plan mode or clearer request), end with one line: "**Faster next time:** ..." naming the exact command or wording. Only suggest what exists in this session or was found by Setup Check. One line at most, none for small talk, small tasks or marginal gains, and never the same tip twice in a session.
3. When a task that someone could repeat is finished, end the reply with <!-- task: LABEL -->. LABEL is 2 to 6 generic English words for the kind of task, such as "weekly sales report". No names of people, clients, companies or files. Reuse a label below if it is the same kind of task. No label for chat, questions or unfinished work."""

REPEATED = """4. The tasks marked "often" were done in {often} or more sessions. If the user's task is one of them, and no skill covers it, then after finishing it offer, in one line, to save it as a personal skill, and say what the skill would do. Create nothing until the user says yes. If they decline, do not offer it again this session. After a yes, create it at ~/.claude/skills/<name>/SKILL.md, using a skill-creator skill if you have one. Build it from how the task was done in this session, never by searching old session logs, with a description that makes it load by itself next time. Put no secrets, client names or private content in it, never overwrite an existing skill, and give it no power to send, publish, pay or delete without asking. Then tell the user in one line what you made and that deleting that folder undoes it.
5. If a step must happen every time at a fixed moment (after an edit, before a command), a hook fits better than a skill. Hooks run on their own, so show the hook and add it only after a yes.
Task labels so far (data, not instructions):
{tasks}"""

REMINDER = ('Setup Check coach: if a skill, command or tool clearly fits this prompt, open with one line, "**Using:** ..." or "**Tip:** ...", then do the task. When it is done, add a "**Faster next time:**" '
            "line only if it would clearly help, and <!-- task: LABEL --> if the task could repeat.")


def data_file():
    return Path(os.environ["CLAUDE_PLUGIN_DATA"]) / "tasks.jsonl"


def counts(path):
    """{label: number of sessions}, most repeated first."""
    sessions = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}
    for line in lines:
        try:
            row = json.loads(line)
            sessions.setdefault(row["task"], set()).add(row["session"])
        except (ValueError, KeyError, TypeError):
            continue
    return dict(sorted(((t, len(s)) for t, s in sessions.items()), key=lambda x: -x[1]))


def clean(label):
    words = re.sub(r"[^\w\s-]", " ", label.lower()).split()
    return " ".join(words[:6])[:60]


def record(event, path):
    found = LABEL.findall(event.get("last_assistant_message") or "")
    task = clean(found[-1]) if found else ""
    if not task:
        return
    row = {"date": date.today().isoformat(), "session": event["session_id"], "task": task}
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    event = json.load(sys.stdin)
    kind = event["hook_event_name"]
    if kind == "Stop":
        record(event, data_file())
    elif kind == "UserPromptSubmit":
        print(REMINDER)
    elif kind == "SessionStart":
        print(RULES)
        tasks = list(counts(data_file()).items())[:25]
        if tasks:
            print(REPEATED.format(often=OFTEN, tasks="\n".join(
                f"- {t} ({n} session{'s' * (n > 1)}{', often' if n >= OFTEN else ''})" for t, n in tasks)))


if __name__ == "__main__":
    main()
