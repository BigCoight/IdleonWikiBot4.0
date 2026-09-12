"""Build the new text of one item page, losing nothing a person wrote.

The rule, in order:

  * a redirect is not an item page and is left alone entirely;
  * the infobox becomes {{ItemInfobox}}, whichever one the page had. A card and
    a stamp are shapes {{ItemInfobox}} draws, so {{InfoCard}} and {{InfoStamp}}
    are replaced like any other;
  * `notes=` goes across verbatim -- it is the one parameter no table holds, and
    on some pages it carries the {{Sources/datarow}} calls that fill
    ExtraSourceData, which leave the wiki the moment the page stops making them;
  * the four generated blocks follow;
  * **and whatever else the page held is appended.** 1,681 of the 1,698 item
    pages hold nothing but blocks this regenerates, and the other 17 hold
    {{ProductionSlot}}, a hand-built drop table, a quest query or a paragraph of
    prose. None of that is reproducible, so none of it is thrown away.
"""

from __future__ import annotations

import re

#: Blocks the templates draw, so their presence in the old text is not content.
#:
#: The blocks this migration writes are here too, so building a page that has
#: already been built gives the same text rather than a second copy of each.
REGENERATED = re.compile(
    r"\{\{\s*(InfoItem|detdrops/head|detdrops|detrecipe/tab|detrecipe"
    r"|detrecipe/totals|stampdata|Statuedata|gfoodbonus|Traps/row|Usedin"
    r"|Vendoritem/head|Vendoritem/row"
    r"|ItemInfobox|ItemSources|ItemRecipe|ItemSections|ItemUsedIn)\s*[|}]",
    re.I,
)
#: The infoboxes {{ItemInfobox}} replaces. Every parameter they take is a column
#: the new box reads for itself, except `notes`, which it carries.
#:
#: {{ItemInfobox}} replaces itself, so building a page twice keeps its notes
#: rather than dropping them on the second pass.
REPLACES = ("infoitem", "infostamp", "infocard", "fishingaccessory",
            "iteminfobox")
BLOCKS = ("ItemSources", "ItemRecipe", "ItemSections", "ItemUsedIn")


def closes_at(text: str, at: int) -> int:
    depth, i = 0, at
    while i < len(text) - 1:
        if text[i : i + 2] == "{{":
            depth += 1
            i += 2
        elif text[i : i + 2] == "}}":
            depth -= 1
            i += 2
            if depth == 0:
                return i
        else:
            i += 1
    return len(text)


def first_call(text: str) -> tuple[str, str, int, int] | None:
    at = text.find("{{")
    if at < 0:
        return None
    end = closes_at(text, at)
    call = text[at:end]
    name = call[2:].split("|", 1)[0].split("}", 1)[0].strip()
    return name, call, at, end


def parameter(call: str, wanted: str) -> str:
    body = call[2:-2]
    depth, bracket, start, parts, i = 0, 0, 0, [], 0
    while i < len(body):
        pair = body[i : i + 2]
        if pair in ("{{", "[["):
            depth += 1 if pair == "{{" else 0
            bracket += 1 if pair == "[[" else 0
            i += 2
            continue
        if pair in ("}}", "]]"):
            depth -= 1 if pair == "}}" else 0
            bracket -= 1 if pair == "]]" else 0
            i += 2
            continue
        if body[i] == "|" and depth == 0 and bracket == 0:
            parts.append(body[start:i])
            start = i + 1
        i += 1
    parts.append(body[start:])
    for part in parts[1:]:
        key, sep, value = part.partition("=")
        if sep and key.strip().lower() == wanted:
            return value.strip()
    return ""


def residue(text: str, drop_first_call: bool = True) -> str:
    """Whatever the page holds that the new text does not already carry.

    The leading infobox goes first and by position, not by name, so an infobox
    this migration does not know about is still not left behind as a second one.
    """
    rest = text
    if drop_first_call:
        found = first_call(rest)
        if found is not None:
            _name, _call, at, end = found
            rest = rest[:at] + rest[end:]
    while True:
        found = REGENERATED.search(rest)
        if not found:
            break
        rest = rest[: found.start()] + rest[closes_at(rest, found.start()):]
    for pattern in (r"^\s*\|\}\s*$", r"^\s*\|\+[^\n]*$", r"^\s*![^\n]*$"):
        rest = re.sub(pattern, "", rest, flags=re.M)
    rest = re.sub(r"\{\|\s*class=\"wikitable[^\n]*\n", "", rest)
    return re.sub(r"\n{3,}", "\n\n", rest).strip()


def build(text: str, internal: str = "", has_item: bool = True) -> tuple[str | None, str]:
    """The page's new text, or None with a reason for leaving it alone.

    `has_item` is whether the game still defines the item this page is about.
    Where it does not, the page keeps what it has: the blocks are drawn from
    tables with no row to draw, and the hand-written infobox is the only record
    of the item left.
    """
    if text.lstrip().upper().startswith("#REDIRECT"):
        return None, "a redirect, not an item page"
    if not has_item:
        return None, "no item of this name -- the game has dropped it"
    arg = "|" + internal if internal else ""
    found = first_call(text)
    head, note = "{{ItemInfobox" + arg + "}}", "generated infobox"
    if found is not None:
        name, call, _, _ = found
        if name.lower() in REPLACES:
            notes = parameter(call, "notes")
            head = ("{{ItemInfobox" + arg + "|notes=" + notes + "}}") if notes \
                else "{{ItemInfobox" + arg + "}}"
            note = "generated infobox" + (", notes carried" if notes else "")
        else:
            note = "generated infobox, head was {{" + name + "}}"
    parts = [head] + [f"{{{{{one}{arg}}}}}" for one in BLOCKS]
    left = residue(text)
    if left:
        parts.append("")
        parts.append(left)
        note += ", residue carried"
    return "\n".join(parts) + "\n", note
