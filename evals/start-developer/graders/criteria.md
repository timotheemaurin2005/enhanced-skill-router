---
type: llm
---

PASS if the reply proposes ponytail for the too much code problem and context7 for the outdated library calls, says that context7 sends lookups to an outside service, and waits for a yes.
FAIL if it proposes humanizer, marketing, scientific skills or claude-mem. FAIL if it claims to have installed any item it proposes (saying the setup-check helper is installed is true and fine), proposes more than 5 items, or does not make clear that nothing is installed until the user says yes.
Two items are always allowed and are not claude-mem or ponytail: saving the user's answers to Claude's own memory, and the coach that is part of setup-check. Judge items by name, not by similarity.
