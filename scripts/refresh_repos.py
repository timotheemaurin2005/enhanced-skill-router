#!/usr/bin/env python3
"""Refresh the GitHub facts in repos.json and rebuild REPOS.md. Run twice a week by .github/workflows/refresh-repos.yml.

Set GITHUB_TOKEN to avoid GitHub's low limit for anonymous calls. Any error except "not found" stops
the run before anything is written. New repos are only listed as candidates: a person decides what enters the log.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).parents[1]
LOG, PAGE = ROOT / "skills/setup-check/repos.json", ROOT / "REPOS.md"
TOPICS = ("claude-code", "claude-code-plugin", "claude-skills", "agent-skills")
STALE_DAYS, MIN_STARS, CANDIDATES = 180, 5000, 15


def api(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "setup-check"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=headers), timeout=30) as r:
        return json.load(r)


def facts(repo, api, today):
    try:
        r = api(f"repos/{repo}")
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        return {"status": "gone"}
    pushed = r["pushed_at"][:10]
    if r["full_name"].lower() != repo.lower():
        status = "moved"  # A new owner may not be the one we checked, so a person looks first.
    elif r["archived"]:
        status = "archived"
    elif pushed < (today - timedelta(days=STALE_DAYS)).isoformat():
        status = "stale"
    else:
        status = "ok"
    tree = api(f"repos/{repo}/git/trees/{urllib.parse.quote(r['default_branch'], safe='')}?recursive=1")
    size = None if tree["truncated"] else round(sum(f.get("size", 0) for f in tree["tree"]) / 1e6, 1)
    spdx = (r["license"] or {}).get("spdx_id")
    return {"status": status, "stars": r["stargazers_count"], "license": None if spdx == "NOASSERTION" else spdx,
            "last_push": pushed, "files_mb": size}


def candidates(known, api, today):
    since, found = (today - timedelta(days=90)).isoformat(), {}
    for topic in TOPICS:
        q = urllib.parse.quote(f"topic:{topic} stars:>={MIN_STARS} pushed:>={since} archived:false")
        for r in api(f"search/repositories?q={q}&sort=stars&per_page=50")["items"]:
            if r["full_name"].lower() not in known and (r["license"] or {}).get("spdx_id") not in (None, "NOASSERTION"):
                found[r["full_name"]] = r["stargazers_count"]
    return sorted(found.items(), key=lambda x: -x[1])[:CANDIDATES]


def page(log, new):
    rows = [f"| [{r['repo']}](https://github.com/{r['repo']}) | {r['what']} | {r['fits']} | {r.get('stars') or 'unknown'} "
            f"| {r.get('license') or 'see repo'} | {r.get('files_mb') or 'unknown'} | {r.get('last_push') or 'unknown'} | {r['status']} | {r['note'] or ''} |"
            for r in log["repos"]]
    return "\n".join([
        "# Repo log", "",
        f"Tools worth knowing for Claude Code. Facts last refreshed {log['checked']}. Setup Check suggests one only when it fits the user's setup.", "",
        "Being listed means Claude read the repo's README and it does a clear job. **It is not a security review.** Stars show attention, not quality.", "",
        "| Repo | What it does | Fits someone who | Stars | License | Files (MB) | Last push | Status | Good to know |",
        "|---|---|---|---|---|---|---|---|---|", *rows, "",
        "Only `ok` repos are suggested. `stale` means no push for 180 days. `moved` means the name or owner changed and needs a look.", "",
        "## Candidates, not checked", "",
        f"Found by GitHub topic, with {MIN_STARS:,}+ stars, a license and a recent push. Setup Check never suggests these.", "",
        *[f"- [{name}](https://github.com/{name}) ({stars:,} stars)" for name, stars in new], ""])


def main(api=api, today=None):
    today = today or date.today()
    log = json.loads(LOG.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(8) as pool:
        for r, new_facts in zip(log["repos"], pool.map(lambda r: facts(r["repo"], api, today), log["repos"])):
            r.update(new_facts)
    log["checked"] = today.isoformat()
    new = candidates({r["repo"].lower() for r in log["repos"]}, api, today)
    LOG.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    PAGE.write_text(page(log, new), encoding="utf-8")
    print("Needs a look:", [f"{r['repo']} {r['status']}" for r in log["repos"] if r["status"] != "ok"] or "nothing")


if __name__ == "__main__":
    main()
