"""A description split into what it does and what the game reads out of a save, which no page can show."""

from __future__ import annotations

import re

from idleonwikibot.core.bonuses import marks

#: A parenthesised aside -- ``(You have ^ Discoveries)``. Whether it is a readout is decided by
#: :func:`_only_readout` on what is inside it, not by the brackets.
READOUT = re.compile(r"\([^()]*\)")

#: A bonus's words' leading amount, which a label of its group leaves out: "Items: % Drop Rate".
LEADING_AMOUNT = re.compile(r"^\s*[-+]?[\d.,\[\]/ ]+")

#: The marks no page can ever carry, from the one place that says so.
_NEVER = frozenset(sign for sign, mark in marks.VOCABULARY.items() if not mark.sayable)


def _only_readout(text: str) -> bool:
    """Whether every mark in this text is one no page can ever carry.

    The test that separates a clause about the upgrade from a clause about the reader. *"You've found # of these
    so far"* has only ``#``, always a tally of the reader's own; *"the $ that does #x Damage"* has ``$`` beside
    it, a number a page sometimes has, so that clause is about the upgrade and stays whole. False for text with
    no mark in it at all: a sentence with nothing to substitute is not a readout of anything.
    """
    found = {character for character in text if character in marks.VOCABULARY}
    return bool(found) and found <= _NEVER


def says(description: str) -> tuple[str, str]:
    """One description split into what it does and what the game reads out.

    A shop description is ``@``-separated lines, and some of what the game writes is a readout of your own save
    (``Total Bonus:+$ POW``, ``(You have ^ Discoveries)``). Those are split off, not dropped: every word the game
    wrote is still published, and a page chooses which part to show. A clause whose only marks are ones no page
    can carry is split, whether a whole ``@`` part, a parenthesised aside or a trailing clause after the last
    comma. **A description is never emptied**: where every part reads as a readout the whole is kept.
    """
    parts = [one.strip() for one in description.split("@")]
    spare = any(part and not part.startswith("Total Bonus") and not _only_readout(part) for part in parts)
    readouts: list[str] = []
    kept: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("Total Bonus") or (spare and _only_readout(part)):
            readouts.append(part)
            continue
        for found in list(READOUT.finditer(part)):
            aside = found.string[found.start():found.end()]
            if _only_readout(aside):
                readouts.append(aside.strip())
                part = part.replace(aside, "", 1).strip()
        head, comma, tail = part.rpartition(",")
        if comma and _only_readout(tail):
            readouts.append(tail.strip())
            part = head.strip()
        if part:
            kept.append(part)
    return " @ ".join(kept), " ".join(readouts)


def without_phrases(text: str, phrases: tuple[str, ...]) -> str:
    """The game's text with each phrase cut from where it starts to the end of its ``@``-separated line, and a
    line left empty dropped. For the phrases a screen fills from a save (*Total Bonus*): the wiki has none to fill
    them."""
    lines: list[str] = []
    for line in text.split("@"):
        cut = min((line.find(one) for one in phrases if one in line), default=-1)
        kept = line[:cut].rstrip() if cut >= 0 else line
        if kept.strip():
            lines.append(kept)
    return "@".join(lines)


def group_label(system: str, words: str) -> str:
    """A group of bonuses labelled by its system and its first bonus's words without their amount:
    ``Items: % Drop Rate``; the system alone where nothing is left."""
    text = LEADING_AMOUNT.sub("", words).strip()
    return f"{system}: {text}" if text else system
