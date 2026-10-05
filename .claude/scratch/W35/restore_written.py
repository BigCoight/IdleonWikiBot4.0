"""Put back written item sources a removal took out although the game does not show them.

Reads a JSON list of [page, item, source, link] and the removal diff that took
them out; each call goes back as the exact line removed, after the page's last
remaining `{{ItemWrittenSourceStore}}` call, or after `{{ItemInfobox}}` where
none is left. A page is refused when its line is not in the diff exactly once,
when the call is already back, or when its revision moves before the save.

    python restore_written.py rows.json removals/event.diff          dry run
    python restore_written.py rows.json removals/event.diff --go
"""

from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

sys.path.insert(0, str(HERE.parent))
from remove_written import norm, params  # noqa: E402

SUMMARY = "Item sources: notes the game's data does not give put back"


def removed_lines(diff: Path) -> dict[str, list[str]]:
    """Each page's removed lines in a unified diff."""
    out: dict[str, list[str]] = collections.defaultdict(list)
    page = ""
    for line in diff.read_text(encoding="utf-8").splitlines():
        if line.startswith("--- "):
            page = line[4:]
        elif line.startswith("-") and not line.startswith("---"):
            out[page].append(line[1:])
    return out


def main() -> None:
    rows = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    lines = removed_lines(Path(sys.argv[2]))
    go = "--go" in sys.argv
    w = Wiki(DEFAULT_API)
    if go:
        w.log_in(*upload.credentials(None, None))
    by_page: dict[str, list[str]] = collections.defaultdict(list)
    refused = []
    for page, item, source, link in rows:
        key = (norm(item), norm(source), norm(link))
        hits = [
            one for one in lines.get(page, [])
            if one.strip().startswith("{{")
            and (lambda p: (norm(p.get("Item", "")), norm(p.get("Source", "")), norm(p.get("Link", ""))))(params(one.strip())) == key
        ]
        if len(hits) != 1:
            refused.append(f"{page}: {len(hits)} removed lines for {key}")
            continue
        by_page[page].append(hits[0])
    done = 0
    for page, back in sorted(by_page.items()):
        got = w._call({"action": "query", "prop": "revisions", "titles": page,
                       "rvprop": "ids|content", "rvslots": "main", "rvlimit": "1"})
        rev = next(iter(got["query"]["pages"].values()))["revisions"][0]
        text = rev["slots"]["main"]["*"]
        if any(one in text for one in back):
            refused.append(f"{page}: already back")
            continue
        out = text.split("\n")
        anchor = max((i for i, l in enumerate(out) if "ItemWrittenSourceStore" in l), default=None)
        if anchor is None:
            anchor = next((i for i, l in enumerate(out) if l.strip().startswith("{{ItemInfobox")), None)
        if anchor is None:
            refused.append(f"{page}: no place to put it back")
            continue
        out[anchor + 1:anchor + 1] = back
        new = "\n".join(out)
        print(f"{page}: +{len(back)}")
        if go:
            check = w._call({"action": "query", "prop": "revisions", "titles": page, "rvprop": "ids", "rvlimit": "1"})
            if next(iter(check["query"]["pages"].values()))["revisions"][0]["revid"] != rev["revid"]:
                refused.append(f"{page}: moved")
                continue
            w.edit(page, new, SUMMARY)
            done += 1
    print(f"{sum(len(b) for b in by_page.values())} lines on {len(by_page)} pages; "
          f"{done} pages written; refused: {refused}")


if __name__ == "__main__":
    main()
