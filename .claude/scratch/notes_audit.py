"""The notes check: every note on the wiki, failing on one that states a game fact the bot can publish.

    python .claude/scratch/notes_audit.py [--version 1.22] [--sections-root DIR] [--out REPORT.json] [--render]
        [--data PAGES.json]

Read-only: pages are read through api.php, nothing is written and no login is
made. Every ``Data:`` notes page and every page calling a Cargo note template
is read, and three tests run:

- **rule**: each declared subject's ``notes_problems`` (``core.wiki.notes.audit``):
  a ``TableNote`` filling a cell the data leaves empty, or naming a row or a
  column its table does not have.
- **game string**: a note whose whole value is a string of the game (the
  bundle or the build's sections), with nothing of the wiki's added (no link,
  icon or template): the value belongs in the data. A game string with the
  wiki's links is the wiki's (a link is the notes page's to add).
- **bonus row**: a row a bonus list's notes add although the list draws the
  same bonus from the game (``.claude/scratch/W43/bonus_rows.json``,
  ``duplicates``).
- **hand row** (``notes_hand_rows.py``): a bonus list's hand row not traced in
  ``.claude/scratch/W55/hand_rows_kept.json``, or one standing for a bonus its list
  now draws from the game.
- **drawn** (``--render``, ``notes_drawn.py``): each note against the cell the
  module draws with the notes page emptied; a note repeating that cell, or
  giving numbers it does not hold, fails.
- **cargo** (``notes_cargo.py``): each Cargo note template's value against the
  data page its table draws (TalentNote against ``Module:Talent/data.json``,
  TomeNote against ``Module:Tome/data.json``); a value the data holds, or one
  differing from it, fails. ``--data`` names a JSON file of data pages (title to
  page) read in place of the live ones, to check a branch before it publishes.

A flagged note kept on purpose is listed in ``.claude/scratch/W43/notes_left.json``,
``.claude/scratch/W52/notes_kept.json`` or ``.claude/scratch/W54/notes_kept.json``
(``page``, ``template``, ``row``, ``field``, ``reason``). The check fails on
any flagged note that file does not list; a listed note no longer flagged is
reported as stale. Exit status 1 on a failure.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from collections.abc import Iterator
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from notes_cargo import cargo_flags  # noqa: E402
from notes_drawn import drawn_flags  # noqa: E402
from notes_hand_rows import hand_row_flags  # noqa: E402

import idleonwikibot.subjects  # noqa: E402
from idleonwikibot.core.extract.source import load_bundle  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.notes import note_calls  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

W43 = ROOT / ".claude" / "scratch" / "W43"
LEFT = W43 / "notes_left.json"
BONUS_ROWS = W43 / "bonus_rows.json"
#: Notes kept on purpose after the drawn test, a row of ``*`` standing for every row of the column.
KEPT = (ROOT / ".claude" / "scratch" / "W52" / "notes_kept.json", ROOT / ".claude" / "scratch" / "W54" / "notes_kept.json")
#: The note templates: ``TableNote`` names its table first, the Cargo ones are the table.
TEMPLATES = ("TableNote", "CompanionNote", "EnemyNote", "GemShopNote", "NPCNote", "QuestNote", "SpelunkingNote",
             "TalentNote", "TomeNote", "TasksNote", "CavernsNote", "SkillMasteryNote", "SailingNote",
             "WrittenSource")
CARGO = ("CompanionNote", "EnemyNote", "GemShopNote", "NPCNote", "QuestNote", "SpelunkingNote", "TalentNote",
         "TomeNote", "TasksNote", "WrittenSource")
#: Fields that are the wiki's by what they hold: pictures, placement, markup.
PRESENTATION = {"img", "image", "picture", "file", "normal", "shiny", "x", "y", "anchor", "hide", "link", "raw",
                "header", "colour", "mark", "form", "page"}
#: Markup that makes a value the wiki's: a link, a template, HTML.
MARKUP = re.compile(r"\[\[|\{\{|<\w|'''|''")
BATCH = 50


def plain(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def notes_pages(wiki: Wiki) -> list[str]:
    """Every ``Data:`` page whose title ends in notes, and every page calling a Cargo note template."""
    spaces = wiki._call({"action": "query", "meta": "siteinfo", "siprop": "namespaces",
                         "format": "json"})["query"]["namespaces"]
    data = next(key for key, one in spaces.items() if one.get("*") == "Data")
    titles: list[str] = []
    more: dict[str, str] = {}
    while True:
        got = wiki._call({"action": "query", "list": "allpages", "apnamespace": data, "aplimit": "500",
                          "format": "json", **more})
        titles += [one["title"] for one in got["query"]["allpages"]]
        if "continue" not in got:
            break
        more = {"apcontinue": got["continue"]["apcontinue"]}
    found = {title for title in titles if title.lower().endswith("notes")}
    for template in CARGO:
        found.update(wiki.embedded_in("Template:" + template))
    return sorted(found)


def read_all(wiki: Wiki, titles: list[str]) -> dict[str, str]:
    texts: dict[str, str] = {}
    for at in range(0, len(titles), BATCH):
        texts.update({k: v for k, v in wiki.read_many(titles[at:at + BATCH]).items() if v is not None})
    return texts


def game_strings(sections: pathlib.Path) -> set[str]:
    """Every whole string of the game: the bundle's string literals and the build's sections' strings,
    lower-cased, underscores as spaces."""
    def norm(text: str) -> str:
        return re.sub(r"\s+", " ", text.replace("_", " ")).strip().lower()

    bundle = load_bundle().data.decode("utf-8", "replace")
    literals = re.findall(r'"((?:[^"\\\n]|\\.){3,200})"', bundle)
    # A row the game writes as one space-separated string holds its strings as words.
    found = {norm(word) for one in literals for word in [one, *one.split(" ")]}

    def walk(value: Any) -> None:
        if isinstance(value, str):
            found.update(norm(word) for word in [value, *value.split(" ")])
        elif isinstance(value, list):
            for one in value:
                walk(one)
        elif isinstance(value, dict):
            for one in value.values():
                walk(one)

    for one in sections.glob("*.json"):
        try:
            walk(json.loads(one.read_text(encoding="utf-8")))
        except ValueError:
            continue
    return found


def notes(texts: dict[str, str]) -> Iterator[dict[str, Any]]:
    """Every filled named argument of every note call: page, template, row, field, value."""
    for page, text in texts.items():
        for template in TEMPLATES:
            for call in note_calls(text, template)[0]:
                table = call.args[0] if template == "TableNote" and call.args else template
                row = call.args[1] if template == "TableNote" and len(call.args) > 1 else "|".join(call.args[:2])
                for field, value in call.named.items():
                    if value and value.strip():
                        yield {"page": page, "template": table, "row": row, "field": field, "value": value,
                               "line": call.line}


def rule_problems(label: str, sections_root: pathlib.Path, read: Any) -> tuple[list[str], list[str]]:
    """Each declared subject's ``notes_problems``; the subjects that could not be built, with why."""
    found: list[str] = []
    skipped: list[str] = []
    source = Source.for_version(Version(label, sections_root))
    for subject in discover(idleonwikibot.subjects):
        try:
            found += subject(source, label).notes_problems(read)
        except Exception as error:  # noqa: BLE001 -- a subject this build cannot make is reported, not fatal
            skipped.append(f"{subject.__name__}: {type(error).__name__}: {str(error)[:120]}")
    return found, skipped


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", default="1.22")
    parser.add_argument("--sections-root", type=pathlib.Path, default=ROOT / "generated" / "sections")
    parser.add_argument("--out", type=pathlib.Path)
    parser.add_argument("--render", action="store_true",
                        help="also compare every note with the cell the game draws (about 15 minutes)")
    parser.add_argument("--data", type=pathlib.Path,
                        help="a JSON file of data pages (title to page) read in place of the live pages")
    args = parser.parse_args()

    wiki = Wiki(DEFAULT_API)
    texts = read_all(wiki, notes_pages(wiki))
    strings = game_strings(args.sections_root / args.version)
    duplicates = {(one["page"], one["list"], one["row"]) for one in
                  json.loads(BONUS_ROWS.read_text(encoding="utf-8"))["duplicates"]} if BONUS_ROWS.exists() else set()
    left = json.loads(LEFT.read_text(encoding="utf-8")) if LEFT.exists() else []
    kept = [one for path in KEPT if path.exists() for one in json.loads(path.read_text(encoding="utf-8"))]
    allowed = {(one["page"], one["template"], one["row"], one["field"]) for one in left + kept}

    flagged: list[dict[str, Any]] = []
    for one in notes(texts):
        said = plain(one["value"])
        if one["field"] in PRESENTATION:
            continue
        if (one["page"], one["template"], one["row"]) in duplicates:
            flagged.append(one | {"test": "bonus row", "why": "the list draws this bonus from the game"})
        elif not MARKUP.search(said) and len(said) >= 8 and " " in said and re.sub(r"\s+", " ", said.replace("_", " ")).lower() in strings:
            flagged.append(one | {"test": "game string", "why": "the value is the game's own string"})

    data = json.loads(args.data.read_text(encoding="utf-8")) if args.data else None
    flagged += cargo_flags(wiki, list(notes(texts)), data)
    flagged += hand_row_flags(wiki, texts, data)
    if args.render:
        flagged += drawn_flags(wiki, texts)

    cache: dict[str, str | None] = {}

    def read(title: str) -> str | None:
        if title not in cache:
            cache[title] = texts.get(title) if title in texts else wiki.read(title)
        return cache[title]

    rules, skipped = rule_problems(args.version, args.sections_root, read)

    failures = [one for one in flagged if (one["page"], one["template"], one["row"], one["field"]) not in allowed
                and (one["page"], one["template"], "*", one["field"]) not in allowed]
    seen = {(one["page"], one["template"], one["row"], one["field"]) for one in flagged}
    stale = [one for one in left if (one["page"], one["template"], one["row"], one["field"]) not in seen]
    report = {"pages": len(texts), "notes": sum(1 for _ in notes(texts)), "flagged": len(flagged),
              "kept": len(flagged) - len(failures), "failures": failures, "rules": rules, "stale": stale,
              "skipped": skipped}
    if args.out:
        args.out.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"{report['pages']} pages, {report['notes']} note values; {len(flagged)} flagged, {report['kept']} kept "
          f"on purpose; {len(failures)} failing; {len(rules)} breaking the notes rule; {len(stale)} stale; "
          f"{len(skipped)} subjects not built")
    for one in failures[:40]:
        print(f"  FAIL {one['test']}: {one['page']} | {one['template']} | {one['row']} | {one['field']}: "
              f"{plain(one['value'])[:80]}")
    for line in rules[:40]:
        print(f"  RULE {line}")
    for line in skipped:
        print(f"  NOT BUILT {line}")
    return 1 if failures or rules else 0


if __name__ == "__main__":
    sys.exit(main())
