"""Split an event page into its hub and one subpage per edition, keeping the wiki's text.

For each event in EVENTS, the live page is cut at its edition toggles
(``{{Toggle|title=<Event> <Year> (...)``). Each edition's section moves to
``Events/<Event>/<Year>`` word for word, with two changes only:

- the toggle opens expanded (``collapsed=``), as a page of its own;
- for an edition drawn from the game, each typed table named in REPLACE is
  replaced by its ``{{#invoke:Events|...}}`` call, and the lines of it the
  wiki alone holds (CARRY) are written after the call, word for word.

The page's ``Sources/datarow`` calls go to the edition their ``Source=`` names,
with ``Link=Events/<Event>`` pointed at the subpage. The hub is the text in
HUBS: an overview and the editions table.

Refused, page by page: a line outside a replaced table missing from the result,
a carried line missing, a replaced span holding a Cargo store call, a datarow
count that differs before and after, text between the sections that belongs to
no edition, and a result that changes when built a second time.

    python .claude/scratch/w3_migrate.py Giftmas               dry run, files under w3_pages/out
    python .claude/scratch/w3_migrate.py Giftmas --sandbox     write to User:BigCoight/sandbox/...
"""

from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = pathlib.Path(".claude/scratch/w3_pages/out")
SANDBOX = "User:BigCoight/sandbox/"
STORES = re.compile(r"\{\{\s*(Sources/datarow|\w+Store|#cargo_store)", re.I)
DATAROW = re.compile(r"^\{\{Sources/datarow\|.*\}\}\s*$")
TOGGLE = re.compile(r"^\{\{Toggle\|title=(?P<title>[^|]*?)(?P<year>\d{4})\b[^|]*\|")

#: Per event and generated edition: (a line inside the typed table, the call
#: replacing it, the lines of it carried word for word after the call).
REPLACE: dict[tuple[str, int], list[tuple[str, str, list[str]]]] = {
    ("Giftmas", 2025): [
        ("|+Ticket Prizes", "{{#invoke:Events|prizes|edition=Giftmas 2025|caption=Ticket Prizes}}",
         ["'''Jackpot Guaranteed in 50 Tries'''"]),
        ("|+Giftmas Shop", "{{#invoke:Events|shop|edition=Giftmas 2025|caption=Giftmas Shop}}", []),
        ("|{{ItemDisplay|Gem}}||{{Chancedisplay|0.1919}}||Gem amount is based on Opened Giftmas Presents",
         "{{#invoke:Events|box|edition=Giftmas 2025|box=Quest113}}", []),
    ],
}

HUBS: dict[str, str] = {
    "Giftmas": """'''Giftmas''' is a winter event. While it runs, defeating monsters drops the edition's box, which is opened for the event's loot. In the editions since 2024, collecting all 50 boxes of a day gives a free play of the event's minigame, which pays [[Events/Shop|Event Points]] and prizes; Event Points are spent in the event shop and unspent ones stay for the next event.

==Editions==
{| class="wikitable"
! Edition !! Dates !! Box !! Minigame
|-
| [[Events/Giftmas/2025|Giftmas 2025]] || December 8, 2025 &ndash; December 31, 2025 || {{ItemDisplay|Giftmas Gift}} || Starry Night Delight
|-
| [[Events/Giftmas/2024|Giftmas 2024]] || December 6, 2024 &ndash; January 3, 2025 || {{ItemDisplay|Giftmas Present}}, {{ItemDisplay|Golden Gift}} || Wheel
|-
| [[Events/Giftmas/2021|Giftmas 2021]] || December 12, 2021 &ndash; January 1, 2022 || {{ItemDisplay|2021 Giftmas Box}} || &mdash;
|-
| [[Events/Giftmas/2020|Giftmas 2020]] || December 29, 2020 &ndash; January 22, 2021 || {{ItemDisplay|Giftmas Box}} || &mdash;
|}
""",
}


def table_span(lines: list[str], marker: str) -> tuple[int, int]:
    """The first and last line of the one table holding ``marker``."""
    found = [at for at, line in enumerate(lines) if line.strip() == marker.strip() or line.startswith(marker)]
    if len(found) != 1:
        raise SystemExit(f"marker {marker!r} on {len(found)} lines")
    start = max(at for at in range(found[0] + 1) if lines[at].startswith("{|"))
    end = min(at for at in range(found[0], len(lines)) if lines[at].startswith("|}"))
    return start, end


def build(event: str, text: str) -> dict[str, str]:
    """The hub and every edition subpage, by title."""
    lines = text.split("\n")
    starts = [(at, int(m["year"])) for at, line in enumerate(lines) if (m := TOGGLE.match(line))]
    if not starts or starts[0][0] != 0:
        raise SystemExit(f"{event}: text before the first edition toggle")
    rows = [at for at, line in enumerate(lines) if DATAROW.match(line)]
    first_row = rows[0] if rows else len(lines)
    if any(not DATAROW.match(lines[at]) and lines[at].strip() for at in range(first_row, len(lines))):
        raise SystemExit(f"{event}: text among the datarows")
    pages: dict[str, str] = {}
    by_year: dict[int, list[str]] = {}
    replaced: set[int] = set()
    for index, (start, year) in enumerate(starts):
        end = starts[index + 1][0] if index + 1 < len(starts) else first_row
        section = lines[start:end]
        spans = []
        for marker, call, carry in REPLACE.get((event, year), []):
            first, last = table_span(section, marker)
            removed = "\n".join(section[first : last + 1])
            if STORES.search(removed):
                raise SystemExit(f"{event} {year}: a replaced table holds a store call")
            for line in carry:
                if line not in removed:
                    raise SystemExit(f"{event} {year}: carried {line!r} is not in its table")
            spans.append((first, last, [call, *carry]))
            replaced.update(range(start + first, start + last + 1))
        body: list[str] = []
        at = 0
        for first, last, instead in sorted(spans):
            body += section[at:first] + instead
            at = last + 1
        body += section[at:]
        body[0] = body[0].replace("|collapsed=y}}", "|collapsed=}}")
        by_year[year] = body
    for at in rows:
        line = lines[at]
        source = re.search(r"\|Source=[^|}]*?(\d{4})", line)
        if source is None or int(source[1]) not in by_year:
            raise SystemExit(f"{event}: datarow names no edition: {line}")
        year = int(source[1])
        moved = line.replace(f"Link=Events/{event}{{{{!}}}}", f"Link=Events/{event}/{year}{{{{!}}}}")
        moved = moved.replace(f"Link=Events/{event}#", f"Link=Events/{event}/{year}#")
        by_year[year].append(moved)
    for year, body in by_year.items():
        pages[f"Events/{event}/{year}"] = "\n".join(body).rstrip("\n") + "\n"
    pages[f"Events/{event}"] = HUBS[event]
    check(event, text, lines, pages, rows, replaced)
    return pages


def check(
    event: str, text: str, lines: list[str], pages: dict[str, str], rows: list[int], replaced: set[int]
) -> None:
    """Every kept line is carried and every datarow is moved once."""
    out = "\n".join(pages.values())
    for at, line in enumerate(lines):
        if at in replaced or at in rows or not line.strip():
            continue
        wanted = line.replace("|collapsed=y}}", "|collapsed=}}")
        if wanted not in out:
            raise SystemExit(f"{event}: line {at + 1} not carried: {line[:80]}")
    for (name, _year), specs in REPLACE.items():
        if name == event:
            for _marker, call, carry in specs:
                assert call in out and all(one in out for one in carry)
    moved = [line for body in pages.values() for line in body.split("\n") if DATAROW.match(line)]
    if len(moved) != len(rows):
        raise SystemExit(f"{event}: {len(rows)} datarows before, {len(moved)} after")


def sandboxed(text: str) -> str:
    """The page as the sandbox shows it: datarows shown, not stored."""
    lines = text.split("\n")
    rows = [line for line in lines if DATAROW.match(line)]
    if not rows:
        return text
    kept = [line for line in lines if not DATAROW.match(line)]
    return "\n".join(kept).rstrip("\n") + "\n\n<pre>\n" + "\n".join(rows) + "\n</pre>\n"


def main() -> None:
    event = sys.argv[1]
    sandbox = "--sandbox" in sys.argv
    w = Wiki(DEFAULT_API)
    title = f"Events/{event}"
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user|content", "rvslots": "main"})
    rev = next(iter(got["query"]["pages"].values()))["revisions"][0]
    print(f"{title}: revision {rev['revid']} by {rev['user']}")
    pages = build(event, rev["slots"]["main"]["*"])
    if build(event, rev["slots"]["main"]["*"]) != pages:
        raise SystemExit(f"{event}: a second build differs")
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in pages.items():
        shown = sandboxed(text)
        (OUT / (name.replace("/", "__") + ".wiki")).write_text(text, encoding="utf-8", newline="\n")
        (OUT / (name.replace("/", "__") + ".sandbox.wiki")).write_text(shown, encoding="utf-8", newline="\n")
        rows = sum(1 for line in text.split("\n") if DATAROW.match(line))
        print(f"  {name}: {len(text.encode()):,} bytes, {rows} datarows")
    if not sandbox:
        return
    w.log_in(*upload.credentials(None, None))
    for name, text in pages.items():
        target = SANDBOX + name
        info = w._call({"action": "query", "format": "json", "titles": target, "prop": "info"})
        page = next(iter(info["query"]["pages"].values()))
        if "missing" not in page:
            raise SystemExit(f"{target} exists; not written")
        w.edit(target, sandboxed(text), f"W3: {name} as split from {title} revision {rev['revid']} (sandbox; datarows shown, not stored)")
        print("  wrote", target)


if __name__ == "__main__":
    main()
