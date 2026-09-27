"""Draw Sailing's two ship upgrade tables from Module:SailingShips.

Each table is a `{{Sailing/shipshead}}` line, 151 `{{Sailing/shipsrow}}` lines
and a closing `|}`; together they filled the page's 2,097,152-byte include
limit. Each becomes one `{{#invoke:SailingShips|table|...}}` carrying the same
caption. Nothing else on the page changes: the text is built on the live page,
the span replaced must be exactly the header, the rows and the close, and the
revision is guarded.

    python scratch/sailing_ships.py                  dry run: diff, render, include size
    python scratch/sailing_ships.py --sandbox --go   write the draft to the sandbox
    python scratch/sailing_ships.py --go             write Sailing
"""

from __future__ import annotations

import difflib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Sailing"
SANDBOX = "User:BigCoight/sandbox/Sailing"
SUMMARY = ("Ship upgrade tables drawn by Module:SailingShips from the game's own rules, "
           "one call per table; the page was over the include limit")
#: The kind each table's caption names -> the module's `upgrade=`.
KINDS = {"Loot": "loot", "Speed": "speed"}
#: One table: its header line, its rows, its close. The rows are counted after.
TABLE = re.compile(
    r"\{\{Sailing/shipshead\|caption=(First 150 upgrades for (\w+) for each ship)\|[\d|]+\}\}\n"
    r"((?:\{\{Sailing/shipsrow\|[^\n]*\}\}\n)+)\|\}"
)

w = Wiki(DEFAULT_API)


def revision(title: str) -> dict[str, object]:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def rebuilt(live: str) -> str:
    """The page with both tables as module calls; refused unless each is whole."""
    found = list(TABLE.finditer(live))
    kinds = [m[2] for m in found]
    if sorted(kinds) != sorted(KINDS):
        raise SystemExit(f"expected one Loot and one Speed table, found {kinds}")
    for m in found:
        rows = m[3].count("{{Sailing/shipsrow")
        if rows != 151:
            raise SystemExit(f"{m[2]}: {rows} rows, expected 151")
    new = TABLE.sub(
        lambda m: f"{{{{#invoke:SailingShips|table|upgrade={KINDS[m[2]]}|caption={m[1]}}}}}", live
    )
    if "Sailing/shipsrow" in new or "Sailing/shipshead" in new:
        raise SystemExit("a ship row is left on the page")
    if TABLE.sub("", new) != new:
        raise SystemExit("building twice changes the page")
    return new


def render(title: str, text: str) -> dict[str, object]:
    got = w._call({"action": "parse", "format": "json", "title": title, "text": text,
                   "contentmodel": "wikitext", "prop": "text|limitreportdata|categories"},
                  post=True)
    body = got["parse"]["text"]["*"]
    limits = {d["name"]: d.get("0") for d in got["parse"]["limitreportdata"]}
    return {
        "include": limits.get("limitreport-postexpandincludesize"),
        "errors": body.count('class="error') + body.count("scribunto-error"),
        "bad": body.count("BAD NUMBER") + body.count("1 in INF"),
        "rows": body.count("<tr"),
        "over": any("include_size" in c["*"] for c in got["parse"]["categories"]),
    }


def main() -> None:
    base = revision(TITLE)
    live = w.read(TITLE) or ""
    new = rebuilt(live)
    print(f"{TITLE}: rev {base['revid']} by {base['user']}, {len(live.encode())} -> "
          f"{len(new.encode())} bytes")
    for line in list(difflib.unified_diff(live.split("\n"), new.split("\n"), lineterm="", n=0))[2:]:
        print("   ", line[:160])
    for label, text in (("live", live), ("draft", new)):
        print(f"  {label}: {render(TITLE, text)}")
    if "--go" not in sys.argv:
        print("nothing written. --sandbox --go writes the sandbox; --go writes Sailing.")
        return
    w.log_in(*upload.credentials(None, None))
    if "--sandbox" in sys.argv:
        w.edit(SANDBOX, new, "Draft: Sailing's ship tables from Module:SailingShips")
        print(f"  wrote {SANDBOX}")
        return
    if revision(TITLE)["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved")
    w.edit(TITLE, new, SUMMARY)
    assert (w.read(TITLE) or "") == new
    print(f"  wrote {TITLE}")


if __name__ == "__main__":
    main()
