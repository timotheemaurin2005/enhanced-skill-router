#!/bin/bash
# Installs the author's Claude Code setup, one group at a time. Mac and Linux.
# Run it with no words for a menu, or name the groups: install.sh design marketing
export CLAUDE_CODE_PLUGIN_GIT_TIMEOUT_MS=${CLAUDE_CODE_PLUGIN_GIT_TIMEOUT_MS:-600000}  # slow connections

plugins_in() {
  case $1 in
    coding) echo "ponytail@setup-check superpowers@claude-plugins-official mattpocock-skills@claude-plugins-official engineering@knowledge-work-plugins karpathy-skills@setup-check code-review@claude-plugins-official pr-review-toolkit@claude-plugins-official commit-commands@claude-plugins-official playwright@claude-plugins-official" ;;
    design) echo "hallmark@setup-check unslop@setup-check impeccable@setup-check ui-ux-pro-max@setup-check diagram-design@setup-check taste@setup-check hairline@setup-check 21st@setup-check astryx@setup-check frontend-design@claude-plugins-official design@knowledge-work-plugins playground@claude-plugins-official" ;;
    marketing) echo "marketing-extras@setup-check marketing@knowledge-work-plugins postonce@setup-check" ;;
    notes) echo "obsidian@setup-check productivity@knowledge-work-plugins" ;;
    data) echo "data@knowledge-work-plugins finance@knowledge-work-plugins" ;;
    writing) echo "humanizer@setup-check i-have-adhd@setup-check" ;;
    claude) echo "skill-creator@claude-plugins-official claude-code-setup@claude-plugins-official claude-md-management@claude-plugins-official agent-sdk-dev@claude-plugins-official cowork-plugin-management@knowledge-work-plugins" ;;
    business) echo "operations@knowledge-work-plugins product-management@knowledge-work-plugins sales-picks@setup-check" ;;
    video) echo "hyperframes@setup-check lemo-opuscar@setup-check" ;;
    apis) echo "postman@claude-plugins-official" ;;
    research) echo "agent-reach@setup-check graphify@setup-check last30days@setup-check career-ops@setup-check rea@setup-check" ;;
    education) echo "socratic-tutor@setup-check understand-anything@setup-check learn-codebase@setup-check" ;;
    tokens) echo "caveman@setup-check headroom@setup-check session-report@claude-plugins-official" ;;
    safety) echo "skillspector@setup-check claude-security@claude-plugins-official" ;;
    *) return 1 ;;
  esac
}
all="coding design marketing notes data writing claude business video apis research education tokens safety"

command -v claude >/dev/null || { echo "Claude Code is not installed yet. Get it here, then run this again: https://code.claude.com/docs/en/overview"; exit 1; }

if [ $# -eq 0 ]; then
  cat <<'MENU'
What do you want help with? The fewer you pick, the better Claude works.

  1  Coding                build, fix, review and ship code
  2  Design                pages, screens and diagrams
  3  Marketing and social  launches, social posts, pages, emails, search
  4  Notes and to-dos      Obsidian notes and task lists
  5  Data and accounts     analysis, charts, dashboards, company accounts
  6  Clearer writing       natural text, short answers
  7  Claude add-ons        make your own skills and plugins
  8  Business and sales    status reports, processes, product plans, sales calls
  9  Video                 make and edit videos, animated explainers
  10 Connecting apps       test and document web APIs with Postman
  11 Research and jobs     Reddit and YouTube, the last 30 days, job ads, project maps
  12 Education             learn a topic or a project by being asked questions
  13 Saving tokens         see where tokens went, very short answers, smaller AI bills
  14 Safety checks         check a skill before you install it, or your own code
  15 Everything            54 add-ons; fills a lot of Claude's memory in every session

MENU
  read -r -p "Type the numbers, such as 2 3, then press Enter: " answer
  for n in ${answer//,/ }; do
    case $n in
      [1-9]|1[0-4]) set -- "$@" "$(echo $all | cut -d' ' -f"$n")" ;;
      15) set -- "$@" everything ;;
      *) echo "'$n' is not on the list. Nothing was installed."; exit 1 ;;
    esac
  done
  [ $# -gt 0 ] || { echo "Nothing picked, nothing installed."; exit 0; }
fi

list="setup-check@setup-check skill-router@setup-check"
for group in "$@"; do
  [ "$group" = everything ] && { for g in $all; do list="$list $(plugins_in $g)"; done; continue; }
  more=$(plugins_in "$group") || { echo "'$group' is not a group. Pick from: $all everything"; exit 1; }
  list="$list $more"
done

add_source() { # name, repo
  case " $list " in *"@$1 "*) ;; *) return ;; esac
  claude plugin marketplace list 2>/dev/null | grep -qw -- "$1" || claude plugin marketplace add "$2" >/dev/null 2>&1 || echo "  Could not add the source $2"
}
echo; echo "Getting ready..."
add_source setup-check timotheemaurin2005/enhanced-skill-router
add_source claude-plugins-official anthropics/claude-plugins-official
add_source knowledge-work-plugins anthropics/knowledge-work-plugins

installed=$(claude plugin list 2>/dev/null)
failed=""
echo "Installing. This can take several minutes."
for plugin in $list; do
  name=${plugin%@*}
  if echo "$installed" | grep -q -- " $name@"; then echo "  already there  $name"
  # Tried twice: most failures are a dropped connection.
  elif why=$(claude plugin install "$plugin" </dev/null 2>&1) || why=$(claude plugin install "$plugin" </dev/null 2>&1); then
    echo "  installed      $name"; installed="$installed $name@"
  else echo "  FAILED         $name: $(echo "$why" | grep -m1 -iE 'failed|error' | cut -c1-200)"; failed="$failed $name"; fi
done

echo
[ -z "$failed" ] || { echo "These did not install:$failed"; echo "Run the same command again to retry. It skips what is already there."; echo; }
echo "Now open a NEW Claude Code session and describe what you want in your own words."
echo "To check your setup at any time, type /setup-check:setup-check"
[ -z "$failed" ]
