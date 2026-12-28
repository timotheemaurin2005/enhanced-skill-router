# Repo log

Tools worth knowing for Claude Code. Facts last refreshed 2026-12-28. Setup Check suggests one only when it fits the user's setup.

Being listed means Claude read the repo's README and it does a clear job. **It is not a security review.** Stars show attention, not quality.

| Repo | What it does | Fits someone who | Stars | License | Files (MB) | Last push | Status | Good to know |
|---|---|---|---|---|---|---|---|---|
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | Makes Claude write the smallest change that fully solves a coding task | Writes code often and gets over-built results | 220993 | MIT | 13.0 | 2026-12-14 | ok |  |
| [heydamir/unslop](https://github.com/heydamir/unslop) | Redesigns AI-looking interfaces: spacing, color, icons, copy, layout | Builds web pages, apps or dashboards | 34760 | CC-BY-4.0 | 1.6 | 2026-12-26 | ok |  |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design vocabulary with critique and audit commands for interfaces | Builds interfaces and wants a design review | 132077 | Apache-2.0 | 102.4 | 2026-12-28 | ok | Overlaps with unslop: suggest one of them. Its README describes optional anonymous telemetry. |
| [blader/humanizer](https://github.com/blader/humanizer) | Rewrites AI-sounding English so it reads naturally | Writes posts, emails or reports in English | 85309 | MIT | 0.3 | 2026-12-28 | ok |  |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Reads and writes Obsidian notes, bases and canvases correctly | Keeps notes in Obsidian | 60133 | MIT | 0.2 | 2026-12-14 | ok |  |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Reads and searches social sites, forums and video transcripts | Researches what people say on Reddit, X, YouTube or Chinese platforms | 128245 | MIT | 1.4 | 2026-12-28 | ok | Fetches from other sites. Check each site's terms and what sign-in it asks for. |
| [obra/superpowers](https://github.com/obra/superpowers) | A full build method: spec, plan, tests first, review | Builds larger software features with Claude | 344907 | MIT | 1.8 | 2026-12-25 | ok | Changes how Claude approaches every coding task. |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Small, separate engineering skills for everyday development | Is a developer who wants to pick single skills instead of a whole method | 359197 | MIT | 0.8 | 2026-12-28 | ok | Overlaps with superpowers: suggest one of them. |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | Keeps goal, corrections and test results in files so work survives a context reset | Runs long tasks that lose track after a reset | 28851 | MIT | 40.1 | 2026-12-27 | ok |  |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | Records sessions and recalls them in later ones | Repeats the same background in every session, beyond what built-in memory covers | 124414 | Apache-2.0 | 113.0 | 2026-12-28 | ok | Stores what happens in sessions on disk, and usage analytics are on by default. A poor fit for confidential work. |
| [jarrodwatts/claude-hud](https://github.com/jarrodwatts/claude-hud) | Shows context use, rate limits and running agents under the prompt | Uses the terminal and runs long sessions or hits limits | 29456 | MIT | 1.3 | 2026-12-17 | ok | Terminal only. Needs Node.js 22.18 or later. |
| [alexgreensh/token-optimizer](https://github.com/alexgreensh/token-optimizer) | Cuts wasted tokens with background hooks and a dashboard | Hits usage limits often | 3419 | see repo | 89.6 | 2026-12-28 | ok | Its license does not allow commercial use. Its hooks step in on file reads. |
| [upstash/context7](https://github.com/upstash/context7) | Fetches current documentation for code libraries | Codes with libraries that change often | 67070 | MIT | 27.7 | 2026-12-28 | ok | Sends library lookups to an outside service. |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Lets Claude open and test web pages in a real browser | Builds or tests websites | 41597 | Apache-2.0 | 0.2 | 2026-12-28 | ok | Needs Node.js. Not needed where the app already has a built-in browser. |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | Reviews code changes line by line | Reviews many pull requests and finds the built-in review too light | 62211 | Apache-2.0 | 19.0 | 2026-12-28 | ok | Also needs its own command-line tool. Try the built-in /code-review first. |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Security analysis and audit skills from a security firm | Audits code for security | 9199 | CC-BY-SA-4.0 | 10.0 | 2026-12-23 | ok | A marketplace of many plugins: install only the ones needed. |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | Draws diagrams as one HTML file in the user's brand | Makes architecture, process or strategy diagrams | 84454 | MIT | 36.0 | 2026-12-26 | ok |  |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Skills for copywriting, SEO, conversion and growth | Does marketing | 68991 | MIT | 8.3 | 2026-12-25 | ok | Around 50 skills, so check the context cost after installing. |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Skills for scientific databases, analysis and lab methods | Does scientific or biomedical research | 62022 | MIT | 291.2 | 2026-12-28 | ok | Very large. Pick single skills when the installer asks. |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic's own skills, including Word, Excel, PowerPoint and PDF files | Creates or edits office documents | 213059 | see repo | 13.2 | 2026-12-22 | ok | No single license for the repo: each skill has its own. |

Only `ok` repos are suggested. `stale` means no push for 180 days. `moved` means the name or owner changed and needs a look.

## Candidates, not checked

Found by GitHub topic, with 5,000+ stars, a license and a recent push. Setup Check never suggests these.

- [morluto/rea](https://github.com/morluto/rea) (513,749 stars)
- [affaan-m/ECC](https://github.com/affaan-m/ECC) (330,856 stars)
- [stablyai/orca](https://github.com/stablyai/orca) (219,521 stars)
- [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (174,529 stars)
- [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) (165,881 stars)
- [farion1231/cc-switch](https://github.com/farion1231/cc-switch) (164,682 stars)
- [garrytan/gstack](https://github.com/garrytan/gstack) (146,181 stars)
- [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) (134,505 stars)
- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (129,178 stars)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (127,142 stars)
- [paperclipai/paperclip](https://github.com/paperclipai/paperclip) (124,963 stars)
- [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) (115,501 stars)
- [pingdotgg/t3code](https://github.com/pingdotgg/t3code) (115,177 stars)
- [tt-a1i/archify](https://github.com/tt-a1i/archify) (114,935 stars)
- [nexu-io/open-design](https://github.com/nexu-io/open-design) (113,827 stars)
