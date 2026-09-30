"""Move the enemy articles onto the enemy templates, keeping every note.

On each page two blocks are rebuilt and nothing else is touched:

    {{InfoEnemy ...}}                    -> {{EnemyInfobox ...}} and the note as plain text
    {{DropTable/head}} {{DropTable...}}  -> {{EnemyDropTable}}

The infobox keeps only `type` and `idleonly`. The article's area, world and
`customarea` must be what the data holds, from the game or from
`enemy_pages.toml`; a page whose place the data does not hold is refused. A page is refused, and left as it is, if the box holds a parameter this
does not know, if a note is not in the result verbatim, if the drop block holds
anything but drop rows, if a drop row names something the game's list for the
monster does not hold (a wiki-only row), if the number of Cargo store calls
changes, or if building the result a second time changes it.

    python .claude/scratch/enemy_migrate.py                  dry run; diffs under scratch/enemy_diffs/
    python .claude/scratch/enemy_migrate.py --sandbox Frog   the draft, with `enemy=`, for a sandbox page
    python .claude/scratch/enemy_migrate.py --go --only Frog write one page
"""

from __future__ import annotations

import difflib
import html
import json
import pathlib
import re
import sys
import time

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

SUMMARY = ("Enemy page on the enemy templates: {{InfoEnemy}} and its {{DropTable}} rows become "
           "EnemyInfobox and EnemyDropTable, drawn from the game's data; the note kept as text")
DIFFS = pathlib.Path(".claude/scratch/enemy_diffs")
DATA = pathlib.Path(".claude/scratch/enemy_renders/Enemy-data.json")
#: Templates that store Cargo rows outside the two blocks; their count must not change.
STORES = re.compile(r"\{\{\s*(Sources/datarow|ItemWrittenSourceStore|\w+Store|#cargo_store|NPCNote|QuestNote)", re.I)
#: What the game says, so the box no longer carries it.
GAME = {"image", "attack", "health", "defence", "speed", "exp", "respawn", "defence0", "crystal", "crystalname",
        "hascard", "nextenemy", "prevenemy", "order", "category", "effect", "bonus", "bones"}
#: The wiki's own answers the box keeps.
KEPT = ("type", "idleonly")
#: Where the monster is: the data holds these now, from the game or `enemy_pages.toml`.
PLACE = {"area", "world", "customarea"}
#: What the article wrote that is no place, and is dropped (decisions/enemies.md).
NO_PLACE = {"fillername", "TutorialA", "TutorialB", "Any", "Random Event", "Tutorial"}
#: The worlds as the wiki spells some of them, to the game's spelling.
SPELLING = {"Yum Yum Desert": "Yum-Yum Desert"}
#: Rows only the wiki had, which the maintainer ruled removed (decisions/enemies.md,
#: "Part 2 answers"): the game's current lists do not hold them.
REMOVED = {
    ("Crystal Glunko", "{{DropTable/coin|1|0}}"),
    ("Floofie", "{{DropTable|Egg Capsule|0.1|1}}"),
    ("Floofie", "{{DropTable|Goldegg Capsule|0.02|}}"),
    ("Shell Snake", "{{DropTable|Gem|0.05|1}}"),
    ("Shell Snake", "{{DropTable|Egg Capsule|0.1|1}}"),
    ("Shell Snake", "{{DropTable|Goldegg Capsule|0.02|1}}"),
}
DROPS = re.compile(r"\{\{\s*(DropTable(?:/(?:head|coin|card|talent|append|recipe))?)\s*[|}\n]")

w = Wiki(DEFAULT_API)


def closes_at(text: str, start: int) -> int:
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


def split(call: str) -> tuple[list[str], dict[str, str]]:
    """A call's positional and named parameters, split on the pipes at its own depth."""
    inner = call[2:-2]
    parts, depth, square, start, at = [], 0, 0, 0, 0
    while at < len(inner):
        two = inner[at:at + 2]
        if two in ("{{", "}}", "[[", "]]"):
            depth += {"{{": 1, "}}": -1}.get(two, 0)
            square += {"[[": 1, "]]": -1}.get(two, 0)
            at += 2
            continue
        if inner[at] == "|" and depth == 0 and square == 0:
            parts.append(inner[start:at])
            start = at + 1
        at += 1
    parts.append(inner[start:])
    positional, named = [], {}
    for part in parts[1:]:
        key, eq, value = part.partition("=")
        if eq and re.fullmatch(r"\s*[A-Za-z][\w ]*\s*", key):
            # A repeated parameter keeps its last value, as MediaWiki does.
            named[key.strip().lower()] = value.strip()
        else:
            positional.append(part.strip())
    return positional, named


def calls(text: str, name: str) -> list[tuple[int, int]]:
    return [(m.start(), closes_at(text, m.start()))
            for m in re.finditer(r"\{\{\s*" + name + r"\s*[|}\n]", text)]


def row_key(template: str, positional: list[str], named: dict[str, str]) -> tuple[str, str] | None:
    """What one old drop row names, as (kind, name); None for the head."""
    first = positional[0] if positional else ""
    if template == "DropTable/head":
        return None
    if template == "DropTable/coin":
        return ("Coin", "Coin")
    if template == "DropTable/card":
        return ("Card", "")
    if template == "DropTable/talent":
        return ("Talent", first)
    if template == "DropTable/recipe":
        return ("Recipe", positional[1] if len(positional) > 1 else "")
    if template == "DropTable/append":
        return ("SubTable", first or named.get("appendsource", ""))
    return ("Item", named.get("item") or first)


def game_keys(row: dict) -> set[tuple[str, str]]:
    out = set()
    for drop in row["drops"]:
        kind = drop["kind"]
        if kind == "Coin":
            out.add(("Coin", "Coin"))
        elif kind == "Card":
            out.add(("Card", ""))
        elif kind == "SubTable":
            out.add(("SubTable", drop["table"]))
        else:
            out.add((kind, html.unescape(drop["name"])))
    return out


def build(title: str, text: str, row: dict, sandbox: bool = False) -> tuple[str, list[str], list[str]]:
    """The new text, the notes it must carry, and any reason to refuse."""
    arg = f"|enemy={title}" if sandbox else ""
    notes, problems, edits = [], [], []
    box = calls(text, "InfoEnemy")
    if len(box) != 1:
        return text, notes, [f"{len(box)} {{{{InfoEnemy}}}} calls"]
    _, named = split(text[box[0][0]:box[0][1]])
    unknown = sorted(set(named) - GAME - set(KEPT) - PLACE - {"notes"})
    if unknown:
        problems.append(f"the box holds parameters this does not know: {unknown}")
    problems += placed(named, row)
    kept = [(key, named[key]) for key in KEPT if named.get(key)]
    new_box = "{{EnemyInfobox" + arg + "".join(f"|{key}={value}" for key, value in kept) + "}}"
    note = named.get("notes", "")
    if note:
        # A note is prose on the page, under the box, where {{InfoEnemy}} drew it.
        notes.append(note)
        new_box += "\n" + note
    edits.append((box[0][0], box[0][1], new_box))

    spans = []
    for found in DROPS.finditer(text):
        if box[0][0] <= found.start() < box[0][1]:
            continue
        spans.append((found.group(1), found.start(), closes_at(text, found.start())))
    if spans:
        start, end = spans[0][1], spans[-1][2]
        inside = text[start:end]
        wanted = game_keys(row)
        for template, s, e in spans:
            positional, row_named = split(text[s:e])
            key = row_key(template, positional, row_named)
            if key is not None and (key[0], html.unescape(key[1])) not in wanted                     and (title, text[s:e]) not in REMOVED:
                problems.append(f"a wiki-only drop row: {text[s:e]}")
        for _, s, e in sorted(spans, key=lambda one: one[1], reverse=True):
            inside = inside[:s - start] + inside[e - start:]
        if inside.strip():
            problems.append(f"text between the drop rows: {inside.strip()[:60]!r}")
        edits.append((start, end, "{{EnemyDropTable" + arg + "}}"))
    edits.sort()
    for (_, e1, _), (s2, _, _) in zip(edits, edits[1:]):
        if s2 < e1:
            problems.append("replaced blocks overlap")
    new = text
    for start, end, replacement in sorted(edits, reverse=True):
        new = new[:start] + replacement + new[end:]
    if not spans:
        anchor = new.index(new_box) + len(new_box)
        new = new[:anchor] + "\n{{EnemyDropTable" + arg + "}}" + new[anchor:]
    for one in notes:
        if one not in new:
            problems.append("a note is not in the result verbatim")
    if len(STORES.findall(new)) != len(STORES.findall(text)):
        problems.append("the number of Cargo store calls changes")
    return new, notes, problems


def placed(named: dict[str, str], row: dict) -> list[str]:
    """Each place the article gives that the data does not hold, as a refusal."""
    problems = []
    area, world, where = named.get("area"), named.get("world"), named.get("customarea")
    if area and area not in NO_PLACE and area != row.get("area"):
        problems.append(f"area {area!r} is not the data's {row.get('area')!r}")
    if world and world not in NO_PLACE and SPELLING.get(world, world) != row.get("world"):
        problems.append(f"world {world!r} is not the data's {row.get('world')!r}")
    crystal_any = row.get("scaled") == "crystal" and where and where.startswith("Any ")
    if where and not crystal_any and where != row.get("where"):
        problems.append(f"customarea {where!r} is not the data's where {row.get('where')!r}")
    return problems


def rows_by_page() -> dict[str, dict]:
    return {one["page"]: one for one in json.loads(DATA.read_text(encoding="utf-8"))["enemies"] if one["page"]}


def main() -> None:
    go = "--go" in sys.argv
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    sandbox = sys.argv[sys.argv.index("--sandbox") + 1] if "--sandbox" in sys.argv else None
    rows = rows_by_page()
    if sandbox:
        text = w.read(sandbox)
        new, _, problems = build(sandbox, text, rows[sandbox], sandbox=True)
        print(new)
        print("\n<!-- problems:", problems, "-->")
        return
    titles, keep = [], ""
    while True:
        ask = {"action": "query", "format": "json", "list": "embeddedin", "eititle": "Template:InfoEnemy",
               "einamespace": "0", "eilimit": "500"}
        if keep:
            ask["eicontinue"] = keep
        got = w._call(ask)
        titles += [o["title"] for o in got["query"]["embeddedin"]]
        keep = got.get("continue", {}).get("eicontinue", "")
        if not keep:
            break
    titles.sort()
    if only:
        titles = [t for t in titles if t in only.split(",")]
    DIFFS.mkdir(exist_ok=True)
    if go:
        w.log_in(*upload.credentials(None, None))
    counts = {"ready": 0, "refused": 0, "no row": 0, "written": 0}
    carried = 0
    for title in titles:
        row = rows.get(title)
        if row is None:
            counts["no row"] += 1
            print(f"  skip   {title}: no row in the data")
            continue
        text = w.read(title)
        new, notes, problems = build(title, text, row)
        if not problems:
            # A second run finds no {{InfoEnemy}} and leaves the page as it is.
            again, _, refusal = build(title, new, row)
            if again != new or not refusal:
                problems.append("building the result a second time changes it")
        if problems:
            counts["refused"] += 1
            print(f"  REFUSE {title}: {'; '.join(problems)}")
            continue
        counts["ready"] += 1
        carried += len(notes)
        diff = "\n".join(difflib.unified_diff(text.splitlines(), new.splitlines(), "before", "after",
                                              lineterm="", n=1))
        (DIFFS / (re.sub(r"[^\w]+", "_", title) + ".diff")).write_text(diff, encoding="utf-8")
        if go:
            base = w._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                            "rvprop": "ids|content", "rvslots": "main", "rvlimit": "1"})
            page = next(iter(base["query"]["pages"].values()))["revisions"][0]
            if page["slots"]["main"]["*"] != text:
                print(f"  REFUSE {title}: it changed while being built")
                continue
            try:
                w.edit(title, new, SUMMARY)
            except WikiError as error:
                print(f"  FAILED {title}: {error}")
                continue
            counts["written"] += 1
            print(f"  wrote  {title}  ({len(notes)} note(s))")
            time.sleep(0.3)
    print(f"\n{counts} | notes carried: {carried}")


main()
