"""Turn an item list page's Cargo queries into {{ItemTable}} calls.

A section is a head template, a query and the `|}` that closes its table. The
query's `where` says which type it lists and which of the four groups it wants,
and everything else in it -- the joins, the fields, the row template -- is what
{{ItemTable}} works out for itself.

A section this cannot read is left exactly as it was and reported, so a page
with one odd query keeps that query rather than losing it.
"""

from __future__ import annotations

import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")

#: A whole section: an optional head template, one query, and its closing `|}`.
SECTION = re.compile(
    r"(?:\{\{[A-Za-z][\w/ ]*?/head\|[^}]*\}\}\n)?"
    r"\{\{#cargo_query:.*?\n\}\}\n?(?:\|\}\n?)?",
    re.S,
)

#: `type="X"` or `type IN ("X", "Y")`, however the query spells the column.
ONE_TYPE = re.compile(r'(?:Items\.)?[Tt]ype\s*(?:=|LIKE)\s*"([^"%]+)"')
MANY_TYPES = re.compile(r'(?:Items\.)?[Tt]ype\s+IN\s*\(([^)]*)\)', re.I)

#: What the old queries said to pick a group.
NOT_OBTAINABLE = re.compile(
    r'(?:NOT\s+SourcesList\s+LIKE\s+"%Unobtainable%"'
    r'|NOT\s+SourcesList\s*=\s*"Unobtainable"'
    r'|SourcesList\s+NOT\s+LIKE\s+"%Unobtainable%")', re.I)
ONLY_UNOBTAINABLE = re.compile(r'SourcesList\s+LIKE\s+"%Unobtainable%"', re.I)
NOT_EVENT = re.compile(r'NOT\s+SourcesList\s+LIKE\s+"%Event%"', re.I)
ONLY_EVENT = re.compile(r'SourcesList\s+LIKE\s+"%Event%"', re.I)

#: Conditions on the item's own name, which `ItemData.Name` answers as well as
#: the old `Items._pageName` did.
BY_NAME = re.compile(r'(NOT\s+)?Items\._pageName\s+(NOT\s+)?LIKE\s+"([^"]+)"', re.I)
IS_NAME = re.compile(r'(NOT\s+)?Items\._pageName\s*=\s*"([^"]+)"', re.I)

#: Columns the old `Items` table spelled differently from `ItemData`. A filter
#: on one of these carries over as a `where` with the new name.
RENAMED = {"misc": "Misc1", "misc2": "Misc2", "skill": "Skill",
           "defence": "Defence", "level": "LevelReqToEquip",
           "class": "ItemClass", "rarity": "Rarity", "tier": "Tier"}
BY_COLUMN = re.compile(
    r"\b(" + "|".join(RENAMED) + r')\s*(=|LIKE)\s*"([^"]*)"', re.I)

#: Everything a `where` may say that this knows how to drop.
KNOWN = [NOT_OBTAINABLE, ONLY_UNOBTAINABLE, NOT_EVENT, ONLY_EVENT,
         ONE_TYPE, MANY_TYPES, BY_NAME, IS_NAME, BY_COLUMN]


#: `{{Resource/head|Materials}}` -- the head template names the section on a
#: page that has no wiki heading for it.
HEAD_NAME = re.compile(r"\{\{[A-Za-z][\w/ ]*?/head\|([^}|]*)")


def caption_for(block: str, text: str, at: int, title: str) -> str:
    """What to call the table: the head template's name, the heading, or the page."""
    found = HEAD_NAME.search(block)
    if found and found.group(1).strip():
        return found.group(1).strip()
    headings = re.findall(r"^=+\s*(.*?)\s*=+\s*$", text[:at], re.M)
    return headings[-1] if headings else title


def convert(title: str, text: str) -> tuple[str, list[str], int]:
    """The page's new text, what could not be read, and how many were changed."""
    problems: list[str] = []
    changed = 0

    def one(match: re.Match[str]) -> str:
        nonlocal changed
        block = match.group(0)
        where = re.search(r"\|where=(.*?)\n", block)
        said = where.group(1).strip() if where else ""

        kinds = [one.strip().strip('"') for one in
                 (MANY_TYPES.search(said).group(1).split(",")
                  if MANY_TYPES.search(said) else [])]
        if not kinds:
            found = ONE_TYPE.search(said)
            kinds = [found.group(1)] if found else []
        # A section may name no type and pick its items by name instead, as the
        # obol lists do. {{ItemTable}} takes an empty type, so what matters is
        # that something narrows the list.
        narrowed = (BY_NAME.search(said) or IS_NAME.search(said)
                    or BY_COLUMN.search(said))
        if not kinds and not narrowed:
            problems.append(f"nothing to select on: {said[:70]}")
            return block

        group = "main"
        if ONLY_UNOBTAINABLE.search(said) and not NOT_OBTAINABLE.search(said):
            group = "unobtainable"
        elif ONLY_EVENT.search(said) and not NOT_EVENT.search(said):
            group = "event"

        # A condition on the name carries over as a `where`, which
        # {{ItemTable}} passes to Cargo against `ItemData`.
        extra = []
        for found in BY_NAME.finditer(said):
            no, no2, like = found.group(1), found.group(2), found.group(3)
            extra.append(f'Name {"NOT " if no or no2 else ""}LIKE "{like}"')
        for found in IS_NAME.finditer(said):
            extra.append(f'Name {"!=" if found.group(1) else "="} "{found.group(2)}"')
        for found in BY_COLUMN.finditer(said):
            column = RENAMED[found.group(1).lower()]
            # The old pages wrote `misc2 LIKE "&Money%"`, meaning `%Money%`:
            # an ampersand where a per cent was meant matches nothing.
            value = found.group(3).replace("&", "%") if found.group(2).upper() == "LIKE" else found.group(3)
            extra.append(f'{column} {found.group(2).upper()} "{value}"')

        # Whatever the where says beyond the type, the group and the name is a condition
        # this cannot turn into a group, and the section is left alone.
        rest = said
        for pattern in KNOWN:
            rest = pattern.sub("", rest)
        rest = re.sub(r"\b(AND|OR)\b", "", rest, flags=re.I).strip(" ()\t")
        if rest:
            problems.append(f"{', '.join(kinds)}: cannot read {rest[:60]!r}")
            return block

        caption = caption_for(block, text, match.start(), title)
        changed += 1
        said_type = ("|type=" + ", ".join(kinds)) if kinds else ""
        # The old queries wrote their alternatives as `(a OR b)` -- a money obol
        # says so in either Misc column. Joining those with AND would ask for
        # both and find nothing.
        joiner = " OR " if re.search(r"\bOR\b", said, re.I) else " AND "
        said_where = ("|where=" + joiner.join(extra)) if extra else ""
        return ("{{ItemTable" + said_type + "|caption=" + caption +
                said_where + "|groups=" + group + "}}\n")

    return SECTION.sub(one, text), problems, changed


if __name__ == "__main__":
    from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

    wiki = Wiki(DEFAULT_API)
    pages = sys.argv[1:]
    for title in pages:
        body = wiki.read(title)
        if body is None:
            print(f"{title}: missing")
            continue
        new, problems, changed = convert(title, body)
        print(f"=== {title}: {changed} section(s) converted, "
              f"{len(problems)} left alone")
        for one in problems:
            print(f"      {one}")
        if changed:
            print("--- new text ---")
            print(new)
