"""Does either board already know an employer? For the weekly search for
employers neither board watches (README, "Weekly employer search").

    python -m eval.known_employer "Hanwha Data Centers" "Tapestry" ...

Prints, per name and board: `watched` (named in config: a board, careers site,
Indeed watch or target list), `on record` (postings stored, with the best
band), or `unknown`. Names are compared without spaces, punctuation or case,
and one may begin the other, so "ON.energy" finds "ONENERGY" and "Scale
Microgrids" finds "Scale Microgrid Solutions". Read the names it prints: a
match can be a sister company.
"""
import json
import re
import sys

import requests

REPOS = ("gabjew90/Job-watcher", "gabjew90/Jess-job-board")
LISTS = ("ats_boards", "workday_boards", "successfactors_boards", "career_sites")
BANDS = ["misfit", "weak", "possible", "strong", "top"]


def key(name: str) -> str:
    name = re.sub(r"\b(inc|llc|ltd|corp|corporation|company|holdings|group)\b\.?", "", name.lower())
    return re.sub(r"[^a-z0-9]", "", name)


def same(a: str, b: str) -> bool:
    a, b = key(a), key(b)
    return bool(a and b) and (a == b or (min(len(a), len(b)) >= 5 and (a.startswith(b) or b.startswith(a))))


def lookup(name: str, config: dict, state: dict) -> str:
    watched = ({e.get("company", "") for k in LISTS for e in config.get(k, [])}
               | set(config.get("indeed_company_watch", [])) | set(config.get("target_employers", [])))
    if hit := sorted(w for w in watched if same(name, w)):
        return "watched: " + ", ".join(hit)
    recs = [r for r in state.values() if same(name, r.get("company", ""))]
    if not recs:
        return "unknown"
    best = max((r.get("band") or "misfit" for r in recs), key=BANDS.index)
    return (f"on record, not watched: {len(recs)} postings, best {best}, as "
            + ", ".join(sorted({r["company"] for r in recs})))


def main(names: list[str]) -> int:
    data = {}
    for repo in REPOS:
        raw = f"https://raw.githubusercontent.com/{repo}/main/"
        data[repo] = [requests.get(raw + p, timeout=60).json() for p in ("config.json", "state/seen_jobs.json")]
    for name in names:
        print(name)
        for repo, (config, state) in data.items():
            print(f"  {repo.split('/')[1]}: {lookup(name, config, state)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
