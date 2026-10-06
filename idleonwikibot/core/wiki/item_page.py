"""One item article's new text, built from the one it has.

The article keeps everything a person wrote and loses everything a table now
draws. In order:

  * a redirect is not an item page and is left alone;
  * the infobox becomes ``{{ItemInfobox}}``, whichever one the page had -- a
    card and a stamp are shapes it draws;
  * ``notes=`` goes across verbatim. It is the one parameter no table holds, and
    on some pages it carries the ``{{Sources/datarow}}`` calls that fill
    ``ExtraSourceData``, which leave the wiki the moment the page stops making
    them;
  * the four generated blocks follow;
  * **and whatever else the page held is appended.** Most item pages hold
    nothing but blocks this regenerates; the rest hold a hand-built drop table,
    a quest query, ``{{ProductionSlot}}`` or a paragraph of prose. None of that
    is reproducible, so none of it is thrown away.

Building a page that has already been built gives the same text, so a run that
is interrupted and repeated does not write a second copy of anything.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

#: Blocks a template draws, so their presence in the old text is not content.
#: The blocks this migration writes are here too, which is what makes a second
#: build give the same page rather than a doubled one.
REGENERATED = re.compile(
    r"\{\{\s*(InfoItem|detdrops/head|detdrops|detrecipe/tab|detrecipe"
    r"|detrecipe/totals|stampdata|Statuedata|gfoodbonus|Traps/row|Usedin"
    r"|Vendoritem/head|Vendoritem/row"
    r"|ItemInfobox|ItemSources|ItemRecipe|ItemSections|ItemUsedIn"
    r"|ItemWrittenSourceStore)\s*[|}]",
    re.I,
)

#: The infoboxes ``{{ItemInfobox}}`` replaces. Every parameter they take is a
#: column it reads for itself, except ``notes``, which it carries. It replaces
#: itself so a second build keeps the notes rather than dropping them.
REPLACES = ("infoitem", "infostamp", "infocard", "fishingaccessory",
            "iteminfobox")

#: The blocks written under the box, in the order they are drawn.
BLOCKS = ("ItemSources", "ItemRecipe", "ItemSections", "ItemUsedIn")

#: What an editor writes to record a source the game's files do not carry. Every
#: one of these has to survive, or the row leaves the wiki with the page.
DATAROW = "{{Sources/datarow"

#: The same thing, transcribed onto the item's own page and filling the bot's
#: own table. Written by the migration, so a rebuild has to recognise it.
WRITTEN_SOURCE = "{{ItemWrittenSourceStore"


@dataclass(frozen=True, slots=True)
class Built:
    """One page's new text, or the reason it was left alone."""

    text: str | None
    note: str

    @property
    def written(self) -> bool:
        return self.text is not None


def closes_at(text: str, at: int) -> int:
    """Where the template call starting at ``at`` ends."""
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
    """The first template call: its name, its whole text, and where it sits."""
    at = text.find("{{")
    if at < 0:
        return None
    end = closes_at(text, at)
    call = text[at:end]
    name = call[2:].split("|", 1)[0].split("}", 1)[0].strip()
    return name, call, at, end


def parameter(call: str, wanted: str) -> str:
    """One named parameter's value, ignoring the pipes inside nested calls."""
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
    this migration does not know about is not left behind as a second one.
    """
    rest = text
    if drop_first_call:
        found = first_call(rest)
        if found is not None:
            _name, _call, at, end = found
            rest = rest[:at] + rest[end:]
    while True:
        block = REGENERATED.search(rest)
        if not block:
            break
        rest = rest[: block.start()] + rest[closes_at(rest, block.start()) :]
    for pattern in (r"^\s*\|\}\s*$", r"^\s*\|\+[^\n]*$", r"^\s*![^\n]*$"):
        rest = re.sub(pattern, "", rest, flags=re.M)
    rest = re.sub(r"\{\|\s*class=\"wikitable[^\n]*\n", "", rest)
    return re.sub(r"\n{3,}", "\n\n", rest).strip()


def existing_notes(text: str) -> str:
    """The text a page already carries under its infobox, if it is notes.

    On a page this has built, what an editor wrote sits between the box and the
    first generated block. On a page it has not, the first thing after the box
    is a block this regenerates, and the notes are still a parameter -- so there
    is nothing here to find and the empty answer is the right one.
    """
    found = first_call(text)
    if found is None:
        return ""
    rest = text[found[3]:]
    stop = REGENERATED.search(rest)
    return rest[: stop.start()].strip() if stop else rest.strip()


def existing_written(text: str) -> str:
    """The ``{{ItemWrittenSourceStore}}`` calls a page already carries.

    A build given no replacement keeps these rather than dropping them: the
    calls are stripped with the rest of the regenerated blocks, and a rebuild
    that is not transcribing has nothing to put back.
    """
    out: list[str] = []
    at = 0
    while True:
        at = text.find(WRITTEN_SOURCE, at)
        if at < 0:
            return "\n".join(out)
        end = closes_at(text, at)
        out.append(text[at:end])
        at = end


def build(text: str, internal: str = "", has_item: bool = True,
          written: str = "") -> Built:
    """The page's new text, or None with a reason for leaving it alone.

    ``has_item`` is whether any item is called what this page is called. Where
    none is, the page keeps what it has, and why is not something this can tell:
    the game may have dropped the item, or renamed it, or the wiki may title the
    page something the game does not call it. All three want a person.

    ``written`` is the item's hand-written sources, transcribed from the hub
    pages that record them, as ``{{ItemWrittenSourceStore}}`` calls. They go
    under the box and above the tables that draw them.
    """
    if text.lstrip().upper().startswith("#REDIRECT"):
        return Built(None, "a redirect, not an item page")
    if not has_item:
        return Built(None, "no item is called this -- dropped, renamed, or a "
                           "title only the wiki uses")
    arg = "|" + internal if internal else ""
    found = first_call(text)
    head, note = "{{ItemInfobox" + arg + "}}", "generated infobox"
    notes = ""
    if found is not None:
        name, call, _, _ = found
        if name.lower() in REPLACES:
            # What an editor wrote goes on the page as text, under the box.
            # It was a parameter of the infobox it replaces, which put prose
            # inside a template call and left it uneditable in place.
            notes = parameter(call, "notes") or existing_notes(text)
            note = "generated infobox" + (", notes carried" if notes else "")
        else:
            note = "generated infobox, head was {{" + name + "}}"
    # The block is regenerated from the hub pages, so it is stripped with the
    # rest. A build given none keeps the one the page already had rather than
    # dropping it: a rebuild that is not transcribing must not delete it.
    written = written or existing_written(text)
    parts = [head]
    if notes:
        parts.append(notes)
    if written:
        parts.append(written)
        note += f", {written.count(WRITTEN_SOURCE)} written source(s)"
    parts += [f"{{{{{one}{arg}}}}}" for one in BLOCKS]
    left = residue(text)
    # Notes already under the box are residue by every other measure, and would
    # be appended a second time at the bottom.
    if notes and notes in left:
        left = left.replace(notes, "", 1).strip()
    if left:
        parts.append("")
        parts.append(left)
        note += ", residue carried"
    return Built("\n".join(parts) + "\n", note)


def kept(before: str, after: str) -> list[str]:
    """What the old text held that the new one does not. Empty is the answer.

    Two things are checked because two things cannot be rebuilt: the
    ``{{Sources/datarow}}`` calls, which exist nowhere but the page making them,
    and the ``notes=`` an editor wrote.
    """
    lost = []
    if before.count(DATAROW) != after.count(DATAROW):
        lost.append(
            f"{before.count(DATAROW)} {DATAROW}}} calls became "
            f"{after.count(DATAROW)}"
        )
    found = first_call(before)
    if found is not None and found[0].lower() in REPLACES:
        notes = parameter(found[1], "notes") or existing_notes(before)
        if notes and notes not in after:
            lost.append(f"the notes, {len(notes)} characters of them")
    return lost


def stable(text: str, internal: str = "") -> bool:
    """Whether building the built page gives the built page again."""
    once = build(text, internal)
    if once.text is None:
        return True
    return build(once.text, internal).text == once.text
