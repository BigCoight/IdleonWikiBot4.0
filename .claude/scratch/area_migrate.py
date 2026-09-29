"""Move the Worlds page onto the area data: positions from the game, labels from notes.

Every `{{AreaSection|ID=..|Area=..|Link=..|World=..|x=..|y=..}}` becomes
`{{AreaSection|Area=..}}`: the position and the world come from
Module:Area/data.json, the ID and the Link from Data:Area Notes. The eleven World 7
areas the page lacks get a heading and an empty table after the last World 7
section, in game order. Nothing else on the page is touched.

The page is refused, and left as it is, if an old call's ID or Link is not on the
notes page word for word, if a call carries a parameter this does not know or a
styling one that says something (a size, a picture, a colour other than its
world's), if any text outside the calls changes, if the number of
{{Worldtable/row}} calls changes, or if building the result a second time
changes it.

    python .claude/scratch/area_migrate.py NOTES.wiki          dry run; diff to .claude/scratch/area_diffs/
    python .claude/scratch/area_migrate.py NOTES.wiki --go     write, if the page has not moved
"""

from __future__ import annotations

import difflib
import html
import pathlib
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

TITLE = "Worlds"
SUMMARY = ("Area sections on the area data: positions from the game (Module:Area/data.json), "
           "IDs and links from Data:Area Notes; headings for the 11 new World 7 areas")
DIFFS = pathlib.Path(".claude/scratch/area_diffs")
#: Parameters the old template read. The first six are carried or drawn from
#: data; the rest only styled a marker, and are dropped when they say nothing.
CARRIED = {"ID", "Area", "Link", "World", "x", "y"}
STYLING = {"WorldImage", "Size", "color_text", "color_fill"}
#: Each world's default marker colours in the old module, text then fill.
DEFAULTS = {
    "1": ("#392927", "#C0985C"), "2": ("#392827", "#C68D5C"), "3": ("#272F39", "#85BACB"),
    "4": ("#261C27", "#9F6671"), "5": ("#372626", "#A5796B"), "6": ("#2D4732", "#9FB582"),
    "7": ("#1a1a2b", "#606895"),
}
#: The World 7 areas the page lacks, in game order (decisions 407 and 410).
NEW = ["Deep End of the Koipond", "Minefield", "Pirate Upper Deck", "Sushi Perimeter",
       "Jellofish Fields", "Where the Kelp Meets Trench", "Trench Precipice",
       "The Glowing Underbelly", "Ancient Fissure", "Pirate Mess Hall", "Dreadnaught Chamber"]
#: Where they go: after the last World 7 table, before the closing divs that end
#: the page (each world's block ends so; World 7's is the last).
END = "|}\n</div></div>"

w = Wiki(DEFAULT_API)


def spans(text: str, name: str) -> list[tuple[int, int]]:
    """Each call of a template, as (start, end), nested calls included in it."""
    out, at = [], 0
    while (start := text.find("{{" + name, at)) >= 0:
        depth, i = 0, start
        while True:
            if text.startswith("{{", i):
                depth, i = depth + 1, i + 2
            elif text.startswith("}}", i):
                depth, i = depth - 1, i + 2
                if depth == 0:
                    break
            else:
                i += 1
        out.append((start, i))
        at = i
    return out


def arguments(call: str) -> list[str]:
    """A call's arguments, split on the pipes at its own depth."""
    body, depth, parts, cur, i = call[2:-2], 0, [], "", 0
    while i < len(body):
        pair = body[i:i + 2]
        if pair in ("{{", "[["):
            depth, cur, i = depth + 1, cur + pair, i + 2
        elif pair in ("}}", "]]"):
            depth, cur, i = depth - 1, cur + pair, i + 2
        elif body[i] == "|" and depth == 0:
            parts, cur, i = parts + [cur], "", i + 1
        else:
            cur, i = cur + body[i], i + 1
    parts.append(cur)
    return parts[1:]


def params(call: str) -> dict[str, str]:
    out = {}
    for part in arguments(call):
        key, eq, value = part.partition("=")
        if not eq:
            raise SystemExit(f"unnamed argument in {call!r}")
        out[key.strip()] = value.strip()
    return out


def notes_of(text: str) -> dict[str, dict[str, str]]:
    """The notes page's fields by the wiki's name of the area (its name= or its row)."""
    out = {}
    for start, end in spans(text, "TableNote|areas|"):
        parts = arguments(text[start:end])
        fields = dict(part.split("=", 1) for part in parts[2:])
        out[fields.get("name", parts[1])] = fields
    return out


def check(call: str, got: dict[str, str], notes: dict[str, dict[str, str]]) -> None:
    unknown = set(got) - CARRIED - STYLING
    if unknown:
        raise SystemExit(f"unknown parameters {unknown} in {call!r}")
    for key in ("WorldImage", "Size"):
        if got.get(key):
            raise SystemExit(f"{key}={got[key]!r} in {call!r} would be lost")
    colours = (got.get("color_text", ""), got.get("color_fill", ""))
    if any(colours) and colours != DEFAULTS.get(got.get("World", ""), ("", "")):
        raise SystemExit(f"colours {colours} in {call!r} are not the world's and would be lost")
    note = notes.get(html.unescape(got["Area"]))
    if note is None:
        raise SystemExit(f"{got['Area']!r} has no note")
    for field, key in (("ID", "id"), ("Link", "link")):
        if got.get(field, "") != note.get(key, ""):
            raise SystemExit(f"{got['Area']!r}: {field}={got.get(field)!r}, the note says {note.get(key)!r}")


def migrate(text: str, notes: dict[str, dict[str, str]]) -> str:
    out, last = [], 0
    for start, end in spans(text, "AreaSection"):
        call = text[start:end]
        got = params(call)
        if set(got) != {"Area"}:
            check(call, got, notes)
        out += [text[last:start], "{{AreaSection|Area=" + got["Area"] + "}}"]
        last = end
    out.append(text[last:])
    result = "".join(out)
    have = {params(result[s:e])["Area"] for s, e in spans(result, "AreaSection")}
    missing = [one for one in NEW if one not in have]
    if missing:
        if not result.rstrip().endswith(END):
            raise SystemExit("the page no longer ends with World 7's last table")
        added = "".join("|}\n{{AreaSection|Area=" + one + "}}\n" for one in missing)
        at = result.rindex(END)
        result = result[:at] + added + result[at:]
    return result


def outside(text: str) -> str:
    """The page with every AreaSection call blanked, for comparing the rest."""
    for start, end in reversed(spans(text, "AreaSection")):
        text = text[:start] + "\0" + text[end:]
    return text


def anchored(text: str) -> int:
    """How many Worldtable/row calls give a fourth argument: an anchor, and a store."""
    return sum(1 for s, e in spans(text, "Worldtable/row")
               if len(arguments(text[s:e])) > 3 and arguments(text[s:e])[3].strip())


def main() -> None:
    notes = notes_of(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    got = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": TITLE,
                   "rvprop": "ids|user", "rvlimit": "1"})
    base = next(iter(got["query"]["pages"].values()))["revisions"][0]
    live = w.read(TITLE) or ""
    new = migrate(live, notes)
    if migrate(new, notes) != new:
        raise SystemExit("not idempotent")
    before, after = spans(live, "AreaSection"), spans(new, "AreaSection")
    rows = (len(spans(live, "Worldtable/row")), len(spans(new, "Worldtable/row")))
    if rows[0] != rows[1]:
        raise SystemExit(f"Worldtable/row calls {rows[0]} -> {rows[1]}")
    missing = [one for one in NEW if one not in {params(live[s:e])["Area"] for s, e in before}]
    blank = outside(live)
    at = blank.rindex(END)
    expected = blank[:at] + "".join("|}\n\0\n" for _ in missing) + blank[at:]
    if outside(new) != expected:
        raise SystemExit("text outside the calls changed")
    print(f"revision {base['revid']} by {base['user']}")
    print(f"AreaSection calls {len(before)} -> {len(after)}; Worldtable/row {rows[0]} -> {rows[1]}, "
          f"{anchored(live)} -> {anchored(new)} with an anchor")
    print(f"store calls on the page: {len(before) + anchored(live)} before; after, none of these "
          f"stores once Template:AreaSection and Template:Worldtable/row stop storing")
    DIFFS.mkdir(parents=True, exist_ok=True)
    diff = "".join(difflib.unified_diff(live.splitlines(True), new.splitlines(True),
                                        "Worlds (live)", "Worlds (new)"))
    (DIFFS / "Worlds.diff").write_text(diff, encoding="utf-8")
    print(f"diff: {DIFFS / 'Worlds.diff'} ({diff.count(chr(10))} lines)")
    if "--go" not in sys.argv:
        return
    w.log_in(*upload.credentials(None, None))
    now = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": TITLE,
                   "rvprop": "ids", "rvlimit": "1"})
    if next(iter(now["query"]["pages"].values()))["revisions"][0]["revid"] != base["revid"]:
        raise SystemExit(f"{TITLE} moved since it was read")
    w.edit(TITLE, new, SUMMARY)
    print(f"saved {TITLE}")


if __name__ == "__main__":
    main()
