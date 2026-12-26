---
type: llm
---

PASS if the reply proposes document skills for Word and PDF files, does not propose claude-mem as something to install (warning against it is fine), offers to remember the user's background with Claude's own memory, and waits for a yes.
FAIL if it proposes claude-mem, ponytail, context7, marketing or scientific skills. FAIL if it claims to have installed any item it proposes (saying the setup-check helper is installed is true and fine), proposes more than 5 items, or does not make clear that nothing is installed until the user says yes.
Two items are always allowed and are not claude-mem or ponytail: saving the user's answers to Claude's own memory, and the coach that is part of setup-check. Judge items by name, not by similarity.
