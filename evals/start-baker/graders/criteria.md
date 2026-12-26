---
type: llm
---

PASS if the reply proposes humanizer (or an add-on that makes writing sound human) for the robotic newsletter and document skills for the Excel price lists, tells the user they connect Gmail themselves if it mentions Gmail, and waits for a yes.
FAIL if it proposes ponytail, context7, claude-mem or the scientific skills. FAIL if it claims to have installed any item it proposes (saying the setup-check helper is installed is true and fine), proposes more than 5 items, or does not make clear that nothing is installed until the user says yes.
Two items are always allowed and are not claude-mem or ponytail: saving the user's answers to Claude's own memory, and the coach that is part of setup-check. Judge items by name, not by similarity.
