"""The helpers more than one subject calls.

This module builds no page. A helper one subject calls lives in that
subject's module.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)

if TYPE_CHECKING:
    from idleonwikibot.core.wiki.subject import Subject

import math
import re
from fractions import Fraction
from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.schedule import update_values
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_repo import ItemRepo


def scaling(one: object) -> dict[str, Any]:
    """One scaling as three fields, or three blanks where there is none."""
    func = getattr(one, "func", "") if one is not None else ""
    return {
        "form": str(func),
        "x1": getattr(one, "x1", None) if one is not None else None,
        "x2": getattr(one, "x2", None) if one is not None else None,
    }


def name_key(name: str) -> str:
    """A talent's name in a form a Cargo query can carry.

    Used for companions as well as talents. **No companion name carries an
    apostrophe today** -- 93 of 93 are clean -- but 18 talent names do, and the
    two lists are written by the same person about the same game; waiting for
    the first one to arrive would mean discovering it as a broken page.

    **Apostrophes are removed, not escaped.** Cargo strips backslashes before
    building SQL, so an apostrophe cannot be escaped into a query -- it ends
    the string and the query fails. Two apostrophes are also italic markup,
    which eats the opening quote as well. Removing them sidesteps both, and
    across the game's 390 distinct talent names it produces **no collisions**.

    Computed here rather than in wikitext so that a page never has to do it: 18
    names carry an apostrophe and the value a query template receives may be
    HTML-escaped, so the same strip written on the wiki has two spellings to
    catch and one chance to be wrong.
    """
    return name.replace("'", "")


#: A parenthesised aside -- ``(You have ^ Discoveries)``. Whether it is a readout
#: is decided by :func:`_only_readout` on what is inside it, not by the brackets.
READOUT = re.compile(r"\([^()]*\)")


#: The marks no page can ever carry, from the one place that says so.
_NEVER = frozenset(
    sign for sign, mark in marks.VOCABULARY.items() if not mark.sayable
)


def _only_readout(text: str) -> bool:
    """Whether every mark in this text is one no page can ever carry.

    The test that separates a clause about the upgrade from a clause about the
    reader. *"You've found # of these so far"* has only ``#``, which is always a
    tally of the reader's own; *"the $ that does #x Damage"* has ``$`` beside it,
    and ``$`` is a number a page sometimes has -- so that clause is about the
    upgrade and stays whole.

    False for text with no mark in it at all, which is most text: a sentence
    with nothing to substitute is not a readout of anything.
    """
    found = {character for character in text if character in marks.VOCABULARY}
    return bool(found) and found <= _NEVER


def says(description: str) -> tuple[str, str]:
    """One description split into what it does and what the game reads out.

    A shop description is `@`-separated lines, and some of what the game writes
    is a **readout of your own save** rather than anything about the upgrade:
    `Total Bonus:+$ POW`, `(You have ^ Discoveries)`, `You've found # of these so
    far`. Those say nothing on a page -- there is no save behind it -- and the
    wiki has never printed one.

    They are **split off rather than dropped**, so every word the game wrote is
    still published and a page chooses which part to show. What is left is the
    sentence that describes the upgrade, marks and all.

    Three shapes are split, and one principle picks all three: a clause whose
    only marks are ones no page can ever carry. It is applied to a whole
    `@`-separated part, to a parenthesised aside inside one, and to a trailing
    clause after the last comma.

    **A description is never emptied.** Where every part of it reads as a
    readout the whole thing is kept, because a row whose only sentence is about
    the reader still has to say something. `Min-Maxed Nova Blasts` is that row:
    its one sentence is *"the best tool you've unlocked, which is the $ that
    does #x Damage"*, and it stays whole.
    """
    parts = [one.strip() for one in description.split("@")]
    spare = any(
        part and not part.startswith("Total Bonus") and not _only_readout(part)
        for part in parts
    )
    readouts: list[str] = []
    kept: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("Total Bonus") or (spare and _only_readout(part)):
            readouts.append(part)
            continue
        for aside in READOUT.findall(part):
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


def price(value: Fraction) -> str:
    """A price as a string a page formats exactly.

    Whole above a hundred, two decimals below it. Kept as a string, as the
    spelunking shop's are: the largest is past 1e60, which no float holds to
    the unit.
    """
    if value >= 100:
        return str(math.floor(value + Fraction(1, 2)))
    cents = math.floor(value * 100 + Fraction(1, 2))
    whole, part = divmod(cents, 100)
    return str(whole) if part == 0 else f"{whole}.{part:02d}"


def multiplier(value: float) -> str:
    """A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it.

    Two decimals always, rounded half up as the game's ``Math.round`` is, a
    value past a million in ``M``: 2 is ``2.00``, 1.3 is ``1.30``. The game's
    trailing ``#`` is dropped, as its screens drop it.
    """
    if value > 1e6:
        return f"{math.floor(value / 1e6 * 100 + 0.5) / 100:.2f}M"
    return f"{math.floor(value * 100 + 0.5) / 100:.2f}"


def geometric(first: Fraction, ratio: Fraction, count: int) -> Fraction:
    """``first * ratio**level`` summed over levels 0 to ``count - 1``."""
    if count <= 0:
        return Fraction(0)
    if ratio == 1:
        return first * count
    return first * (ratio**count - 1) / (ratio - 1)


def item_field(field: str, value: Any) -> dict[str, Any]:
    """One field of an item's row, or nothing where it holds nothing.

    A nested block is skipped here rather than flattened: those are tables of
    their own. Everything else is written as the kind Cargo declares -- a whole
    number as a number, and anything else as the text it renders to, because an
    enum written straight out reaches the page as ``TypeGen.dQuest``.
    """
    if value is None or value == "" or isinstance(value, (dict, list)):
        return {}
    if isinstance(value, bool):
        # A false flag is left off, where a zero is kept. They are not the same
        # fact: a helmet with 0 weapon power *has* weapon power and it is zero,
        # while a source that is not worked out at runtime simply has nothing to
        # say about it. 110 of 6,284 source rows are true, so writing the other
        # 6,174 out costs 80 KB of a 2 MB page to say nothing.
        return {field: 1} if value else {}
    if isinstance(value, int):
        return {field: value}
    if isinstance(value, float):
        return {field: whole(value)}
    return {field: str(value)}


def without_phrases(text: str, phrases: tuple[str, ...]) -> str:
    """The game's text with each phrase cut from where it starts to the end of its
    ``@``-separated line, and a line left empty dropped. For the phrases a
    screen fills from a save (*Total Bonus*): the wiki has none to fill them."""
    lines = []
    for line in text.split("@"):
        cut = min((line.find(one) for one in phrases if one in line), default=-1)
        kept = line[:cut].rstrip() if cut >= 0 else line
        if kept.strip():
            lines.append(kept)
    return "@".join(lines)


def chance_text(value: float | None) -> str:
    """A chance as a table draws it: ``{{Chancedisplay}}`` of its figure, a dash for none."""
    if value is None or value <= 0:
        return "&mdash;"
    found = re.match(r"^(\d)\.(\d+)e([-+]\d+)$", f"{value:.14e}")
    assert found is not None
    lead, rest, exponent = found.group(1), found.group(2), int(found.group(3))
    if exponent >= 0:
        text = re.sub(r"\.$", "", f"{value:.15f}".rstrip("0"))
    else:
        text = ("0." + "0" * (-exponent - 1) + lead + rest).rstrip("0")
    return "{{Chancedisplay|" + text + "}}"


def index_number(_subject: object, one: Any) -> int:
    """A row's number, as its picture is named: its index. A subject's ``number``."""
    return int(one.index)


def monster_name(monsters: MonsterRepo, key: str) -> str:
    """A monster's name with its words spaced, or its key where the repository has none."""
    one = monsters.get(key)
    return spaced(one.name) if one is not None else key


def cost_item(items: ItemRepo, prefix: str, cost_type: float) -> dict[str, str]:
    """The item an upgrade costs, named ``<prefix><cost type>``: its id and the game's name for it."""
    item_id = f"{prefix}{int(cost_type)}"
    item = items.get(item_id)
    return {"id": item_id, "name": spaced(item.display_name) if item is not None else item_id}


def tournament_shop_update(subject: Subject) -> dict[str, Any]:
    """How often the Tournament shop's readings are taken and the newest one
    (:mod:`core.wiki.schedule`). A subject's ``update_values``."""
    return update_values(one.taken for one in subject.source.repo(TournamentShopHistoryRepo).as_list)
