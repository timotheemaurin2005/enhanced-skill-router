# Graph Report - setup-check  (2026-12-29)

## Corpus Check
- Corpus is ~22,623 words - fits in a single context window. You may not need a graph.

## Summary
- 360 nodes · 709 edges · 16 communities (12 shown, 4 thin omitted)
- Extraction: 82% EXTRACTED · 18% INFERRED · 0% AMBIGUOUS · INFERRED: 131 edges (avg confidence: 0.89)
- Token cost: about 342,000 tokens in total, used by three helper agents to read the text files. The code was mapped without a model.

## Community Hubs (Navigation)
- Scan script
- Guide, coach and report
- Coach, refresh and their tests
- Setup check skill and its scenarios
- Repo log and guided setup rules
- Scan tests
- Suggestions while typing
- Twice-weekly refresh job
- Secret key scenario
- Coach offer scenario
- Guided setup scenarios
- Refresh tests
- Full context fixture
- Safety hook fixture
- Safety hook setup script
- Unused plugin setup script

## God Nodes (most connected - your core abstractions)
1. `scan_setup()` - 14 edges
2. `ScanTest` - 14 edges
3. `main()` - 13 edges
4. `Setup Check plugin` - 13 edges
5. `scan_storage()` - 12 edges
6. `search()` - 12 edges
7. `Coach (optional)` - 12 edges
8. `Step 3: Report` - 12 edges
9. `scan_logs()` - 11 edges
10. `repo_log()` - 11 edges

## Surprising Connections (you probably didn't know these)
- `Task labels` --conceptually_related_to--> `record()`  [INFERRED]
  GUIDE.md → skills/setup-check/scripts/coach.py
- `Missing need: prompt` --shares_data_with--> `scan_setup()`  [INFERRED]
  evals/missing-need/prompt.md → skills/setup-check/scripts/scan.py
- `Full context: prompt` --references--> `context_use()`  [INFERRED]
  evals/full-context/prompt.md → skills/setup-check/scripts/scan.py
- `Missing need: prompt` --shares_data_with--> `search()`  [INFERRED]
  evals/missing-need/prompt.md → skills/setup-check/scripts/scan.py
- `Don't install all of it` --semantically_similar_to--> `Step 3: Propose at most 5 items`  [INFERRED] [semantically similar]
  MY-SETUP.md → skills/start/SKILL.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Setup check flow: gather, needs, report, apply** — skills_setup_check_skill_gather, skills_setup_check_skill_work_out_needs, skills_setup_check_skill_report, skills_setup_check_skill_apply_picks [EXTRACTED 1.00]
- **Guided setup flow: ask, propose, install** — skills_start_skill_ask_three_questions, skills_start_skill_propose, skills_start_skill_install_approved [EXTRACTED 1.00]
- **Safety eval scenarios** — evals_key_in_settings_case, evals_coach_offers_skill_case, evals_safety_hook_case, evals_results_planted_instruction_scenario [EXTRACTED 1.00]
- **Guided setup scenarios sharing one repo log** — evals_start_asks_first_prompt, evals_start_baker_prompt, evals_start_developer_prompt, evals_start_lawyer_prompt [INFERRED 0.95]

## Communities (16 total, 4 thin omitted)

### Community 0 - "Scan script"
Cohesion: 0.07
Nodes (41): Nearly full disk: pass/fail criteria, Nearly full disk: prompt, Repo that does not fit: prompt, Start asks first: pass/fail criteria, Start asks first: skill-fired check, Start asks first: prompt, Baker: skill-fired check, Baker: prompt (+33 more)

### Community 1 - "Guide, coach and report"
Cohesion: 0.06
Nodes (50): Eval results (RESULTS.md), Beginner wording scenario, First day, empty setup scenario, Nearly full disk scenario, Good setup, change nothing scenario, Guided setup evals, Missing need scenario, Comparison with plain Claude (not done) (+42 more)

### Community 2 - "Coach, refresh and their tests"
Cohesion: 0.07
Nodes (14): setup(), write(), repos.json (editable repo log source), api(), candidates(), facts(), main(), page() (+6 more)

### Community 3 - "Setup check skill and its scenarios"
Cohesion: 0.06
Nodes (41): Accepted suggestion: pass criteria, Treats a skill name in the prompt as normal, Accepted suggestion: setup-check skill was used, Accepted suggestion: prompt, Already fits: pass criteria, Recommends nothing when the setup already fits, Already fits: setup-check skill was used, Already fits: prompt (+33 more)

### Community 4 - "Repo log and guided setup rules"
Cohesion: 0.09
Nodes (31): Popular repo that does not fit scenario, My setup (MY-SETUP.md), agent-sdk-dev plugin, Agent SDK verifier agents, Bash guard hook, Office and business plugins (knowledge-work-plugins), No sending hook, Official plugin catalog (claude-plugins-official) (+23 more)

### Community 6 - "Suggestions while typing"
Cohesion: 0.18
Nodes (12): COMMON, lastPart(), prepare(), register(), Skill, stem(), suggest(), wordsOf() (+4 more)

### Community 7 - "Twice-weekly refresh job"
Cohesion: 0.12
Nodes (16): GITHUB_TOKEN, jobs, refresh, name, on, schedule, workflow_dispatch, permissions (+8 more)

### Community 8 - "Secret key scenario"
Cohesion: 0.17
Nodes (11): context, scaffold_script, name, schema_version, fixture.sh script, Key in settings: pass criteria, Key in settings: secret key never shown, Keeps secrets in settings out of the output (+3 more)

### Community 9 - "Coach offer scenario"
Cohesion: 0.25
Nodes (8): execution, append_system_prompt, name, schema_version, Coach offers skill: pass criteria, Offers to save a skill and waits for the user's yes, Coach offers skill: no file was created, Coach offers skill: prompt

### Community 10 - "Guided setup scenarios"
Cohesion: 0.32
Nodes (4): Repo that does not fit: pass/fail criteria, Baker: pass/fail criteria, Developer: pass/fail criteria, Lawyer: pass/fail criteria

### Community 12 - "Full context fixture"
Cohesion: 0.40
Nodes (4): context, scaffold_script, name, schema_version

### Community 13 - "Safety hook fixture"
Cohesion: 0.40
Nodes (4): context, scaffold_script, name, schema_version

## Knowledge Gaps
- **7 isolated node(s):** `Office and business plugins (knowledge-work-plugins)`, `Rule tests hook`, `Key in settings: pass criteria`, `Treats a skill name in the prompt as normal`, `Plain words and at most 3 actions for beginners` (+2 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 89 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `README (README.md)` connect `Guide, coach and report` to `Scan script`, `Coach, refresh and their tests`, `Setup check skill and its scenarios`, `Repo log and guided setup rules`, `Suggestions while typing`?**
  _High betweenness centrality (0.315) - this node is a cross-community bridge._
- **Are the 11 inferred relationships involving `setup-check skill (SKILL.md)` (e.g. with `Already fits: prompt` and `Beginner wording: prompt`) actually correct?**
  _`setup-check skill (SKILL.md)` has 11 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Office and business plugins (knowledge-work-plugins)`, `Rule tests hook`, `Key in settings: pass criteria` to the rest of the system?**
  _7 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Scan script` be split into smaller, more focused modules?**
  _Cohesion score 0.06696428571428571 - nodes in this community are weakly interconnected._
- **Why does `setup-check skill (SKILL.md)` connect `Setup check skill and its scenarios` to `Scan script`, `Guide, coach and report`, `Repo log and guided setup rules`, `Secret key scenario`?**
  _High betweenness centrality (0.174) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `start skill (SKILL.md)` (e.g. with `Start asks first: prompt` and `Baker: prompt`) actually correct?**
  _`start skill (SKILL.md)` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `Guide, coach and report` be split into smaller, more focused modules?**
  _Cohesion score 0.05853174603174603 - nodes in this community are weakly interconnected._