"""Split an event page into its hub and one subpage per edition, keeping the wiki's text.

For each event in HUB_LEADS, the live page is cut at its edition toggles
(``{{Toggle|title=... (<Month> <Day>, <Year> ...``); the edition's year is the
first year its title names. Each edition's section moves to
``Events/<Event>/<Year>`` word for word, with these changes only:

- the toggle opens expanded (``collapsed=``), as a page of its own;
- a line before the first toggle (``__notoc__``) opens every subpage;
- for an edition drawn from the game, each typed table named in REPLACE is
  replaced by its ``{{#invoke:Events|...}}`` call, and the lines of it the
  wiki alone holds (CARRY) follow the call word for word; INSERT adds a
  generated table the page did not have, after a named line.

A ``Sources/datarow`` goes to the edition its ``Source=`` names, or else its link
text (EDITION_OF); its ``Link=`` then points at the subpage. A datarow naming no
edition stays on the hub, its link pointed at the hub's title. The hub is the
text in HUB_LEADS, the editions table, and those datarows. PAGES_NEW are
editions with no section on the page.

Refused, page by page: a line outside a replaced table missing from the result,
a carried line missing, a replaced span holding a Cargo store call, a datarow
count that differs before and after, text among the datarows, text before the
first toggle other than a magic word, and a result that changes when built a
second time. Writing: subpages must not exist; the hub must still be at the
revision read.

    python .claude/scratch/w3_migrate.py <Event>              dry run, files under w3_pages/out
    python .claude/scratch/w3_migrate.py <Event> --sandbox    write to User:BigCoight/sandbox/...
    python .claude/scratch/w3_migrate.py <Event> --go         write the articles
"""

from __future__ import annotations

import pathlib
import re
import sys
from collections.abc import Callable
from typing import Any

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

OUT = pathlib.Path(".claude/scratch/w3_pages/out")
SANDBOX = "User:BigCoight/sandbox/"
STORES = re.compile(r"\{\{\s*(Sources/datarow|\w+Store|#cargo_store)", re.I)
DATAROW = re.compile(r"^\{\{Sources/datarow\|.*\}\}\s*$")
TOGGLE = re.compile(r"^\{\{Toggle\|title=[^|]*?\b(?P<year>\d{4})\b")
COLLAPSED = re.compile(r"\|collapsed=[^|}]*")
MAGIC = re.compile(r"^(__\w+__)?\s*$")
SHOP_HEAD = "!Upgrade!!{{Icons|Event Point|18}} Price!!Description"
UNSPENT = "Unspent {{ItemDisplay|Event Point}} will carry over to the next event."
JACKPOT = "'''Jackpot Guaranteed in 50 Tries'''"


def box(edition: str, item: str, box_id: str) -> list[str]:
    return ["", f"{{{{ItemDisplay|{item}}}}} can drop:", f"{{{{#invoke:Events|box|edition={edition}|box={box_id}}}}}"]


#: Per event and generated edition: (a line inside the typed table, the call
#: replacing it, the lines of it carried word for word after the call).
REPLACE: dict[tuple[str, int], list[tuple[str, str, list[str]]]] = {
    ("Giftmas", 2025): [
        ("|+Ticket Prizes", "{{#invoke:Events|prizes|edition=Giftmas 2025|caption=Ticket Prizes}}", [JACKPOT]),
        ("|+Giftmas Shop", "{{#invoke:Events|shop|edition=Giftmas 2025|caption=Giftmas Shop}}", []),
        ("|{{ItemDisplay|Gem}}||{{Chancedisplay|0.1919}}||Gem amount is based on Opened Giftmas Presents",
         "{{#invoke:Events|box|edition=Giftmas 2025|box=Quest113}}", []),
    ],
    ("Anniversary", 2026): [
        ("|+5th Year Ticket Prizes",
         "{{#invoke:Events|prizes|edition=Anniversary 2026|caption=5th Year Ticket Prizes}}", [JACKPOT]),
        (SHOP_HEAD, "{{#invoke:Events|shop|edition=Anniversary 2026|caption=}}", []),
    ],
    ("Valenslimes Day", 2026): [
        ("|+Bittersweet Bites Prizes",
         "{{#invoke:Events|prizes|edition=Valenslimes Day 2026|caption=Bittersweet Bites Prizes}}", [JACKPOT]),
        (SHOP_HEAD, "{{#invoke:Events|shop|edition=Valenslimes Day 2026|caption=}}", []),
    ],
    ("Goldrush", 2026): [
        ("|+Pots o' Gold Prizes",
         "{{#invoke:Events|prizes|edition=Goldrush 2026|caption=Pots o' Gold Prizes}}", [JACKPOT]),
        (SHOP_HEAD, "{{#invoke:Events|shop|edition=Goldrush 2026|caption=}}", []),
    ],
}

#: Per event and edition: (the line to insert after, the lines inserted).
INSERT: dict[tuple[str, int], list[tuple[str, list[str]]]] = {
    ("Anniversary", 2026): [(UNSPENT, box("Anniversary 2026", "Anniversary Box", "Quest85"))],
    ("Valenslimes Day", 2026): [(UNSPENT, box("Valenslimes Day 2026", "Choco Box", "Quest40"))],
    ("Goldrush", 2026): [(UNSPENT, box("Goldrush 2026", "Edible Coin", "Quest117"))],
    ("Summer Break", 2025): [(UNSPENT, [
        "",
        "'''Buried Treasure''' prizes, drawn from the game's version 1.00:",
        "{{#invoke:Events|prizes|edition=Summer Break 2025|caption=Buried Treasure Prizes}}",
    ])],
}


def _field(line: str, name: str) -> str | None:
    found = re.search(rf"\|{name}=([^|}}]*)", line)
    return found[1] if found else None


def _link_text(line: str) -> str | None:
    found = re.search(r"\|Link=[^|}]*?\{\{!\}\}([^|}]*)", line)
    return found[1] if found else None


def _anniversary(line: str) -> int | None:
    for text in (_field(line, "Source"), _link_text(line)):
        for nth, year in (("3rd", 2024), ("4th", 2025), ("5th", 2026)):
            if text and re.search(rf"\b{nth}\b", text):
                return year
    return None


def _dated(line: str) -> int | None:
    found = re.search(r"\b(20\d\d)\b", _field(line, "Source") or "")
    return int(found[1]) if found else None


def _undated(_line: str) -> int | None:
    return None


#: Which edition a datarow belongs to; None keeps it on the hub.
EDITION_OF: dict[str, Callable[[str], int | None]] = {
    "Giftmas": _dated,
    "Valenslimes Day": _dated,
    "Anniversary": _anniversary,
    "Summer Break": _undated,
    "Easter": _undated,
    "Falloween": _undated,
    "Goldrush": _undated,
}

#: The titles a datarow's link may name for the event (the page and its redirects).
LINK_TITLES: dict[str, list[str]] = {"Valenslimes Day": ["Valenslimes Day", "Valentslimes Day"]}

PAGES_NEW: dict[str, dict[int, str]] = {
    "Summer Break": {2026: """'''Summer Break 2026''' ran from June 21, 2026 to July 8, 2026. Its tables are drawn from the game's version 1.19b.

==Announcement==
From the [[Changelog/2026|v1.19 changelog]]:
* Summer Event is HERE, with all the classic rewards you love, and a BIG NEW REWARDS you WONT wanna miss!
* BIG NEW REWARD: The one of a kind PET BONUS TOKEN! Defeat one monster to receive it, and use it to get the bonus of ANY pet you want... yea, ANY! Note that you only get the bonus and not the pet itself, but if you DO get the pet later, your token is REFUNDED and you can use it on a different pet bonus! See INFO DUMP for details. (yes you can collect multiple of this item, but you only get one token to use)
* Skeleton Keys: Earned from the Event Game "Buried Treasure", these can give Prisma Bubble Fragments, Cosmic Balls, or Gold Balls. Or you could save them in the hopes they give better rewards in the future, but maybe the rewards will be worse.... I wouldn't just make it worse in the future though, would I?
* New EVENT EXCLUSIVE Friend Bonus: +% EXTRA KILLS! There'll be new friend bonuses every event, sometimes from older events, so while this isn't your only chance to get this new bonus, it will be for a long time!

==Buried Treasure==
{{#invoke:Events|prizes|edition=Summer Break 2026|caption=Buried Treasure Prizes}}

==Event Shop==
{{#invoke:Events|shop|edition=Summer Break 2026}}

==Summer Cooler==
{{#invoke:Events|box|edition=Summer Break 2026|box=Quest49}}

==Golden Oyster==
{{#invoke:Events|box|edition=Summer Break 2026|box=Quest88}}

==Skeleton Key==
{{#invoke:Events|uses|edition=Summer Break 2026|item=Quest120}}
"""},
}

#: Dates of an edition the page has no section for.
NEW_DATES = {("Summer Break", 2026): "June 21, 2026 &ndash; July 8, 2026"}

HUB_LEADS = {
    "Giftmas": "'''Giftmas''' is a winter event. While it runs, defeating monsters drops the edition's box, which is opened for the event's loot. In the editions since 2024, collecting all 50 boxes of a day gives a free play of the event's minigame, which pays [[Events/Shop|Event Points]] and prizes; Event Points are spent in the event shop and unspent ones stay for the next event.",
    "Anniversary": "The '''Anniversary''' event celebrates IdleOn's release. While it runs, defeating monsters drops {{ItemDisplay|Anniversary Box}}es, which are opened for the event's loot. In the editions with a minigame, collecting all 50 boxes of a day gives a free play of it, which pays [[Events/Shop|Event Points]] and prizes.",
    "Summer Break": "'''Summer Break''' is a summer event. While it runs, defeating monsters drops {{ItemDisplay|Summer Cooler}}s, up to 50 a day, which are opened for the event's loot. Event Points from the event are spent in the [[Events/Shop|event shop]].",
    "Valenslimes Day": "'''Valenslimes Day''' is a February event. While it runs, defeating monsters drops {{ItemDisplay|Choco Box}}es, up to 50 a day, which are opened for the event's loot. In the editions since 2025, collecting all 50 boxes of a day gives a free play of the event's minigame, which pays [[Events/Shop|Event Points]] and prizes.",
    "Goldrush": "'''Goldrush''' is a March event. While it runs, defeating monsters drops {{ItemDisplay|Edible Coin}}s, up to 50 a day, which are opened for the event's loot; collecting all 50 of a day gives a free play of the event's minigame, Pots o' Gold, which pays [[Events/Shop|Event Points]] and prizes.",
    "Easter": "'''Easter''' is a spring event. While it runs, defeating monsters drops {{ItemDisplay|Egg Capsule}}s, which are opened for the event's loot.",
    "Falloween": "'''Falloween''' is an autumn event. While it runs, defeating monsters drops {{ItemDisplay|Falloween Treat}}s, which are opened for the event's loot.",
}


def _editions_table(rows: list[tuple[int, str]], event: str) -> str:
    lines = ['{| class="wikitable"', "! Edition !! Dates"]
    for year, dates in rows:
        lines += ["|-", f"| [[Events/{event}/{year}|{event} {year}]] || {dates}"]
    return "\n".join([*lines, "|}"])


def table_span(lines: list[str], marker: str) -> tuple[int, int]:
    """The first and last line of the one table holding ``marker``."""
    found = [at for at, line in enumerate(lines) if line.startswith(marker)]
    if len(found) != 1:
        raise SystemExit(f"marker {marker!r} on {len(found)} lines")
    start = max(at for at in range(found[0] + 1) if lines[at].startswith("{|"))
    end = min(at for at in range(found[0], len(lines)) if lines[at].startswith("|}"))
    return start, end


def _relinked(event: str, line: str, target: str) -> str:
    for title in LINK_TITLES.get(event, [event]):
        line = line.replace(f"|Link=Events/{title}{{{{!}}}}", f"|Link={target}{{{{!}}}}")
        line = line.replace(f"|Link=Events/{title}#", f"|Link={target}#")
    return line


def build(event: str, text: str) -> dict[str, str]:
    """The hub and every edition subpage, by title."""
    lines = text.split("\n")
    starts = [(at, int(m["year"])) for at, line in enumerate(lines) if (m := TOGGLE.match(line))]
    if not starts:
        raise SystemExit(f"{event}: no edition toggle")
    preamble = [line for line in lines[: starts[0][0]] if line.strip()]
    if not all(MAGIC.match(line) for line in preamble):
        raise SystemExit(f"{event}: text before the first edition toggle")
    rows = [at for at, line in enumerate(lines) if DATAROW.match(line)]
    first_row = rows[0] if rows else len(lines)
    if any(not DATAROW.match(lines[at]) and lines[at].strip() for at in range(first_row, len(lines))):
        raise SystemExit(f"{event}: text among the datarows")
    by_year: dict[int, list[str]] = {}
    replaced: set[int] = set()
    for index, (start, year) in enumerate(starts):
        if year in by_year:
            raise SystemExit(f"{event}: two sections for {year}")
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
        for after, added in INSERT.get((event, year), []):
            found = [i for i, line in enumerate(section) if line == after]
            if len(found) != 1:
                raise SystemExit(f"{event} {year}: {after!r} on {len(found)} lines")
            spans.append((found[0] + 1, found[0], added))
        body: list[str] = list(preamble)
        at = 0
        for first, last, instead in sorted(spans):
            body += section[at:first] + instead
            at = last + 1
        body += section[at:]
        body[len(preamble)] = COLLAPSED.sub("|collapsed=", body[len(preamble)])
        by_year[year] = body
    hub_rows: list[str] = []
    for at in rows:
        line = lines[at]
        year = EDITION_OF[event](line)
        if year is None:
            hub_rows.append(_relinked(event, line, f"Events/{event}"))
            continue
        if year not in by_year:
            raise SystemExit(f"{event}: datarow names {year}, which has no section: {line}")
        by_year[year].append(_relinked(event, line, f"Events/{event}/{year}"))
    pages: dict[str, str] = {}
    for year, body in by_year.items():
        pages[f"Events/{event}/{year}"] = "\n".join(body).rstrip("\n") + "\n"
    for year, new in PAGES_NEW.get(event, {}).items():
        pages[f"Events/{event}/{year}"] = new
    dates = []
    for year in sorted({*by_year, *PAGES_NEW.get(event, {})}, reverse=True):
        title = next((line for line in lines if (m := TOGGLE.match(line)) and int(m["year"]) == year), None)
        found = re.search(r"title=[^(|]*\(([^)]*)\)", title or "")
        shown = found[1].replace(" - ", " &ndash; ").replace(" to ", " &ndash; ") if found else NEW_DATES[(event, year)]
        dates.append((year, shown))
    hub = HUB_LEADS[event] + "\n\n==Editions==\n" + _editions_table(dates, event) + "\n"
    if hub_rows:
        hub += "\n" + "\n".join(hub_rows) + "\n"
    pages[f"Events/{event}"] = hub
    check(event, lines, pages, rows, replaced)
    return pages


def check(event: str, lines: list[str], pages: dict[str, str], rows: list[int], replaced: set[int]) -> None:
    """Every kept line is carried and every datarow is moved once."""
    out = "\n".join(pages.values())
    for at, line in enumerate(lines):
        if at in replaced or at in rows or not line.strip():
            continue
        wanted = COLLAPSED.sub("|collapsed=", line) if TOGGLE.match(line) else line
        if wanted not in out:
            raise SystemExit(f"{event}: line {at + 1} not carried: {line[:80]}")
    for (name, _year), specs in REPLACE.items():
        if name == event:
            for _marker, call, carry in specs:
                if call not in out or not all(one in out for one in carry):
                    raise SystemExit(f"{event}: {call} or its carried lines missing")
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


def revision(w: Wiki, title: str) -> dict[str, Any] | None:
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                   "rvprop": "ids|user|content", "rvslots": "main"})
    page = next(iter(got["query"]["pages"].values()))
    return page["revisions"][0] if "revisions" in page else None


def main() -> None:
    event = sys.argv[1]
    mode = "sandbox" if "--sandbox" in sys.argv else "go" if "--go" in sys.argv else "dry"
    w = Wiki(DEFAULT_API)
    title = f"Events/{event}"
    rev = revision(w, title)
    assert rev is not None
    print(f"{title}: revision {rev['revid']} by {rev['user']}")
    live = rev["slots"]["main"]["*"]
    pages = build(event, live)
    if build(event, live) != pages:
        raise SystemExit(f"{event}: a second build differs")
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in pages.items():
        stem = name.replace("/", "__")
        (OUT / f"{stem}.wiki").write_text(text, encoding="utf-8", newline="\n")
        (OUT / f"{stem}.sandbox.wiki").write_text(sandboxed(text), encoding="utf-8", newline="\n")
        rows = sum(1 for line in text.split("\n") if DATAROW.match(line))
        print(f"  {name}: {len(text.encode()):,} bytes, {rows} datarows")
    if mode == "dry":
        return
    w.log_in(*upload.credentials(None, None))
    # Subpages first, so the datarows are stored there before the hub drops them.
    for name in [one for one in pages if one != title] + [title]:
        target = SANDBOX + name if mode == "sandbox" else name
        text = sandboxed(pages[name]) if mode == "sandbox" else pages[name]
        now = revision(w, target)
        if name == title and mode == "go":
            if now is None or now["revid"] != rev["revid"]:
                raise SystemExit(f"{target} moved since revision {rev['revid']}; not written")
            w.edit(target, text, f"W3: {event} is now an overview; each edition is on its own subpage")
        else:
            if now is not None:
                raise SystemExit(f"{target} exists; not written")
            w.edit(target, text, f"W3: {name} split from [[{title}]] revision {rev['revid']}: "
                   "the edition's text word for word, its game tables drawn from Module:Events")
        print("  wrote", target)


if __name__ == "__main__":
    main()
