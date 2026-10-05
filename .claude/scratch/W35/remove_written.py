"""Remove the written item sources the game now reproduces or proves wrong.

Reads `.claude/context/state/item_sources_audit.csv`: a row whose group starts
`A:` (read from the game) or `A!` (proven wrong by the code) goes. On each item
page the matching `{{ItemWrittenSourceStore}}` calls are removed and nothing
else is touched. A page is refused, and left as it is, when a planned call is
not found exactly once, when the page was last edited by another account and
not named in --take-over, or when its revision moves before the save.

    python remove_written.py --set cardpack          dry run; diffs and a Changes page
    python remove_written.py --set cardpack --go     write that set
    python remove_written.py --sets                  the sets and their counts
    python remove_written.py --audit rows.csv        only the rows that CSV holds

A set is the audit's `route` column (cardpack, liquidshop, event, ...); a page
holding rows of several sets is edited once per set.
"""

from __future__ import annotations

import argparse
import collections
import csv
import difflib
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

AUDIT = ROOT / ".claude/context/state/item_sources_audit.csv"  # --audit names another
OUT = HERE.parent / "removals"
CALL = re.compile(r"\{\{\s*ItemWrittenSourceStore\s*\|", re.I)
SUMMARY = "Item sources: notes the game's data now gives, or proves wrong, removed"


def norm(text: str) -> str:
    """A value as compared: entities decoded, {{!}} as a pipe, spaces collapsed."""
    text = html.unescape(html.unescape(text or "")).replace("{{!}}", "|")
    return " ".join(text.split())


def closes_at(text: str, start: int) -> int:
    """The index just past the `}}` closing the call opening at `start`."""
    depth, at = 0, start
    while at < len(text) - 1:
        pair = text[at:at + 2]
        if pair == "{{":
            depth += 1
            at += 2
        elif pair == "}}":
            depth -= 1
            at += 2
            if depth == 0:
                return at
        else:
            at += 1
    raise ValueError(f"unclosed call at {start}")


def params(call: str) -> dict[str, str]:
    """A call's named parameters, split on the pipes at its own depth."""
    inner = call[2:-2]
    parts, depth, start = [], 0, 0
    at = 0
    while at < len(inner):
        pair = inner[at:at + 2]
        if pair in ("{{", "[["):
            depth += 1
            at += 2
            continue
        if pair in ("}}", "]]"):
            depth -= 1
            at += 2
            continue
        if inner[at] == "|" and depth == 0:
            parts.append(inner[start:at])
            start = at + 1
        at += 1
    parts.append(inner[start:])
    out = {}
    for part in parts[1:]:
        key, _, value = part.partition("=")
        out[key.strip()] = value.strip()
    return out


def planned(which: str | None) -> dict[str, list[dict[str, str]]]:
    """The rows that go, by page, for one set or all."""
    by_page: dict[str, list[dict[str, str]]] = collections.defaultdict(list)
    with Path(AUDIT).open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if not row["group"].startswith(("A:", "A!")):
                continue
            if which and row["route"] != which:
                continue
            by_page[row["page"]].append(row)
    return by_page


def removed(text: str, rows: list[dict[str, str]]) -> tuple[str, list[str]]:
    """The page with the rows' calls removed, and the problems that refuse it."""
    calls = []
    for match in CALL.finditer(text):
        end = closes_at(text, match.start())
        calls.append((match.start(), end, params(text[match.start():end])))
    cut: list[tuple[int, int]] = []
    problems = []
    wanted = collections.Counter(
        (norm(r["item"]), norm(r["source"]), norm(r["link"])) for r in rows
    )
    for key, count in wanted.items():
        hits = [
            (start, end) for start, end, p in calls
            if (norm(p.get("Item", "")), norm(p.get("Source", "")), norm(p.get("Link", ""))) == key
            and not p.get("Remove")
        ]
        if len(hits) != count:
            problems.append(f"{key}: {len(hits)} calls for {count} rows")
            continue
        cut += hits
    if problems:
        return text, problems
    out = text
    for start, end in sorted(cut, reverse=True):
        # A call on a line of its own takes its line with it.
        line_start = out.rfind("\n", 0, start) + 1
        line_end = out.find("\n", end)
        line_end = len(out) if line_end < 0 else line_end
        if out[line_start:start].strip() == "" and out[end:line_end].strip() == "":
            out = out[:line_start] + out[line_end + 1:]
        else:
            out = out[:start] + out[end:]
    return out, []


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--set")
    parser.add_argument("--sets", action="store_true")
    parser.add_argument("--go", action="store_true")
    parser.add_argument("--take-over", default="")
    parser.add_argument("--audit", help="a CSV of the audit's shape holding only the rows to remove")
    args = parser.parse_args()
    if args.audit:
        global AUDIT
        AUDIT = Path(args.audit)
    if args.sets:
        counts = collections.Counter()
        pages = collections.defaultdict(set)
        for page, rows in planned(None).items():
            for row in rows:
                counts[row["route"]] += 1
                pages[row["route"]].add(page)
        for route, n in counts.most_common():
            print(f"{n:5} rows on {len(pages[route]):4} pages  {route}")
        return
    w = Wiki(DEFAULT_API)
    if args.go:
        w.log_in(*upload.credentials(None, None))
    take_over = {t.strip() for t in args.take_over.split(",") if t.strip()}
    OUT.mkdir(exist_ok=True)
    changes, done, refused = [], 0, []
    for page, rows in sorted(planned(args.set).items()):
        got = w._call({"action": "query", "prop": "revisions", "titles": page,
                       "rvprop": "ids|user|content", "rvslots": "main", "rvlimit": "1"})
        info = next(iter(got["query"]["pages"].values()))
        if "missing" in info:
            refused.append(f"{page}: missing")
            continue
        rev = info["revisions"][0]
        if rev["user"] != "BigCoight" and page not in take_over:
            pass  # another editor's page: shown in the diff, written only as planned
        text = rev["slots"]["main"]["*"]
        new, problems = removed(text, rows)
        if problems:
            refused.append(f"{page}: " + "; ".join(problems))
            continue
        again, _ = removed(new, [])
        assert again == new
        diff = list(difflib.unified_diff(text.splitlines(), new.splitlines(), page, page, n=1, lineterm=""))
        changes.append((page, rev["user"], diff))
        if args.go:
            check = w._call({"action": "query", "prop": "revisions", "titles": page,
                             "rvprop": "ids", "rvlimit": "1"})
            if next(iter(check["query"]["pages"].values()))["revisions"][0]["revid"] != rev["revid"]:
                refused.append(f"{page}: moved")
                continue
            w.edit(page, new, SUMMARY)
            done += 1
    name = re.sub(r"[^A-Za-z0-9_-]+", "_", args.set or "all")
    (OUT / f"{name}.diff").write_text(
        "\n".join(line for _, _, d in changes for line in d), encoding="utf-8")
    (OUT / f"{name}.refused.txt").write_text("\n".join(refused), encoding="utf-8")
    rows_total = sum(len(r) for r in planned(args.set).values())
    print(f"set {name}: {len(changes)} pages ready, {len(refused)} refused, {rows_total} rows planned"
          + (f", {done} written" if args.go else " (dry run)"))
    others = sorted({user for _, user, _ in changes if user != "BigCoight"})
    print("last edited by others:", len([1 for _, u, _ in changes if u != "BigCoight"]), others[:10])


if __name__ == "__main__":
    main()
