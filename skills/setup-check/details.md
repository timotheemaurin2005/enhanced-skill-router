# Details for the setup report

Use this only when the user asks for details or asks about one area. Give the parts they asked about, or all of them for "show me the details". Leave out a part that has nothing in it. Numbers are welcome here, but still explain each technical word the first time.

- **Needs**: each need with its evidence and status (covered, covered but unused, missing), then "N of M needs covered and used". Count only needs marked covered.
- **Broken**: `hook_failures`, with the date of the last one.
- **Switch off**: every enabled item with 0 uses and no matching need, with its estimated tokens per session. Also anything loaded twice: `same_name_in_several_places`, or the same skill under two names in your own skill list. The same name does not prove the same content, so compare descriptions.
- **Add**: up to 5, each with what it does, the evidence, context cost if known, review status and repo link. For a repo from the log: "in the Setup Check log, not a security review", the date in `facts_checked`, and its disk space. Say how many repos you compared, how many are installed and how many fit.
- **Storage**: `disk_free_gb`, `plugins_mb` and the size of session logs.
- **Context**, meaning everything Claude can see at once:
  - Before the first prompt: `loaded_at_start` as a share of `window`, and its largest parts.
  - During sessions: `median_fullest_point_per_session`, `auto_compactions` and `percent_of_context_read_that_was_there_at_the_start`.
  - What filled it: the largest tools in `estimated_tool_result_tokens_by_tool`, and `tool_results_over_10k_tokens`. Suggest narrower searches, smaller pages, or a subagent that returns only the answer.
- **Token use**: dates covered, prompts, output per prompt, average context per request, and friction (errors, interruptions, repeat reads). `tool_errors` and `hook_failures` are separate counts: never explain one with the other. Give a cause only if you checked it.
- **Prompting**: at most 2 tips, only where the numbers support them.
- **Coach**: only if `coach_on` is false and `usage` covers at least 3 sessions. One line: it names the skill that fits when you send a prompt, and is turned on with `claude plugin install setup-check@setup-check --config coach=true`.
