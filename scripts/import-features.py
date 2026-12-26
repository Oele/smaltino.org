#!/usr/bin/env python3
"""Read Smaltino's feature table into data/features.json for the Features page.

    scripts/import-features.py <smaltino checkout> [site root]

docs/FEATURES.md in Oele/smaltino is the one table of what each app can do, kept up to date with every
change. This reads it at build time, so the site shows the table as it is in the repository: its sections,
each feature, and for web, Android and iOS whether it is there ("yes", "partly", "no" or "does not apply").
The totals are counted here, never written down by hand. The notes after a cell's status, and the Dutch
room notes in HTML comments, are left out.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

STATUSES = ("yes", "partly", "no", "does not apply")
STATUS = re.compile(r"(yes|partly|no|does not apply)\b", re.I)
# A link to a page beside the table, such as (EMOJI.md): on the site it goes to that page on GitHub.
BESIDE = re.compile(r"\]\((?![a-z][a-z0-9+.-]*:|[/#])([^)\s]+)\)", re.I)
DOCS = "https://github.com/Oele/smaltino/blob/main/docs/"


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def status(cell):
    m = STATUS.match(re.sub(r"<!--.*?-->", "", cell).strip())
    return m.group(1).lower() if m else None


def parse(text):
    sections, clients, current = [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        if not line.startswith("|"):
            continue
        row = cells(line)
        if row[0] == "Feature":
            clients = row[1:]
            continue
        if set("".join(row)) <= set("-: "):
            continue
        if clients is None:
            continue
        if row[0].startswith("**") and not any(row[1:]):
            current = {"title": row[0].strip("*").strip(), "rows": []}
            sections.append(current)
            continue
        if current is None or len(row) != len(clients) + 1:
            sys.exit(f"docs/FEATURES.md:{n}: a row that does not fit the table")
        found = [status(c) for c in row[1:]]
        if None in found:
            sys.exit(f"docs/FEATURES.md:{n}: a cell that does not start with {', '.join(STATUSES)}")
        current["rows"].append({"feature": BESIDE.sub(rf"]({DOCS}\1)", row[0]), "status": found})
    if not sections or not clients:
        sys.exit("docs/FEATURES.md: no feature table found")
    return clients, sections


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    site = Path(sys.argv[2]) if len(sys.argv) == 3 else Path(__file__).resolve().parent.parent
    clients, sections = parse((src / "docs/FEATURES.md").read_text(encoding="utf-8"))
    totals = []
    for i, client in enumerate(clients):
        count = {s: sum(r["status"][i] == s for sec in sections for r in sec["rows"]) for s in STATUSES}
        totals.append({"client": client, **{s.replace(" ", "_"): v for s, v in count.items()},
                       "applies": count["yes"] + count["partly"] + count["no"]})
    git = ["git", "-C", str(src), "log", "-1"]
    full = subprocess.check_output(git + ["--format=%H"], text=True).strip()
    date = subprocess.check_output(git + ["--format=%cs"], text=True).strip()
    data = {
        "clients": clients,
        "totals": totals,
        "sections": sections,
        "features": sum(len(s["rows"]) for s in sections),
        "source_url": f"https://github.com/Oele/smaltino/blob/{full}/docs/FEATURES.md",
        "commit": full[:7],
        "commit_url": f"https://github.com/Oele/smaltino/commit/{full}",
        "commit_date": date,
    }
    (site / "data").mkdir(exist_ok=True)
    (site / "data" / "features.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{data['features']} features in {len(sections)} sections; "
          + ", ".join(f"{t['client']} {t['yes']}/{t['applies']}" for t in totals))


if __name__ == "__main__":
    main()
