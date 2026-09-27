"""The buff caverns: the Harp, the Lamp, the Jars, the Gambit and the Bell's methods.

Numbers the game computes are ported from its rules and checked against their
text by the suite; numbers it stores are read from `HolesInfo` and
`LampWishes`.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.caverns.holes_info import holes_info, number, said
from idleonwikibot.models.world5.hole.lamp_wish import LampWish
from idleonwikibot.repos.world5.hole.lamp_wish_repo import LampWishRepo

#: The harp's strings: what a strum does, then ``@``, then its level bonus.
HARP_STRINGS = 45
#: Each string's level bonus per level (``HarpStringLVbonus``); 0 on a string
#: the game has not made, whose text is a placeholder.
HARP_STRING_BONUS = 47
#: The harp's notes the game has made; the tenth is the last with a picture.
HARP_NOTES = 10
#: The Bell's improvement methods, and each method's base cost
#: (``BellCosts``: ``HolesInfo[42][t]``).
BELL_METHODS, BELL_COSTS = 60, 42
#: What each jar gives, and the collectibles: ``NAME|value|kind|text``.
JAR_BONUSES, COLLECTIBLES = 65, 67
#: The Gambit's bonuses: ``value|grows|note|text``, where a note of ``no`` is none.
GAMBIT_BONUSES = 71

#: ``LampBonuses``: the per-level values of each wish that grants several
#: bonuses, and the wish they belong to (``Holes[21][min(11, 4 + 2t)]``).
LAMP_BONUSES = "25,10,8;15,40,10;20,35,12;5,1,1;2,2,2"
#: The Lamp's Infinite Resources wish gives ``25 * level`` hundredths
#: (``LampBonuses(99)``); the second figure is the rule's quarter of it.
INFINITE_WISH, INFINITE_PER_LEVEL = 7, 0.25


def harp_rows(source: Source) -> dict[str, Any]:
    """The harp's strings and notes.

    A string's text is split at ``@`` into what a strum does and its level
    bonus. A note's cost (``HarpNewNote_Cost``) is
    ``150 * (1 + k) ** 1.5 * 4.5 ** k`` for the note after the ``k``-th, paid in
    note ``k - 1`` of the Hole's resources.
    """
    info = holes_info(source)
    strings = []
    for at, text in enumerate(info[HARP_STRINGS]):
        strum, _, bonus = said(text).partition("@")
        per_level = number(info[HARP_STRING_BONUS][at])
        strings.append({
            "string": at,
            "strum": strum.strip(),
            "bonus": bonus.replace("LV bonus:", "").strip(),
            "perLevel": per_level,
            "made": per_level != 0,
        })
    notes = [{"note": 0, "cost": None}] + [
        {"note": k + 1, "cost": round(150 * (1 + k) ** 1.5 * 4.5**k, 2)} for k in range(HARP_NOTES - 1)
    ]
    return {"strings": strings, "notes": notes}


def lamp_rows(source: Source) -> list[dict[str, Any]]:
    """The Lamp's wishes, in the order it lists them.

    ``unlock`` is what the Lamp's first wish costs at the level that opens
    this one (``LampWishCost(0)``: ``1 + 2k + k**2``); ``base`` and ``perLevel``
    are the cost of each further wish (``LampWishCost(t)``: ``floor(level *
    column 2 + column 1)``), None for the two wishes whose cost is a curve of
    their own. ``values`` are the per-level bonuses ``LampBonuses`` grants.
    A wish costing 999 is one the game has not made.
    """
    groups = [[number(v) for v in group.split(",")] for group in LAMP_BONUSES.split(";")]
    by_wish = {min(11, 4 + 2 * g): values for g, values in enumerate(groups)}
    by_wish[INFINITE_WISH] = [INFINITE_PER_LEVEL, INFINITE_PER_LEVEL / 4]
    rows = []
    for at, wish in enumerate(source.repo(LampWishRepo).as_list):
        assert isinstance(wish, LampWish)
        made = float(wish.x1) < 999
        curve = at in (0, 2)
        rows.append({
            "wish": at,
            "name": said(wish.name),
            "unlock": None if at == 0 else 1 + 2 * (at - 1) + (at - 1) ** 2,
            "base": number(wish.x1) if made and not curve else None,
            "perLevel": number(wish.x2) if made and not curve else None,
            "made": made,
            "values": by_wish.get(at, []),
            "description": said(wish.desc),
        })
    return rows


def jar_rows(source: Source) -> dict[str, Any]:
    """The jars, their collectibles, and which rupies each jar gives.

    A jar's cost (``JarNewJar_Cost``) is ``50 * (1 + k) ** 1.5 * 4.8 ** k`` for
    the jar after the ``k``-th, paid in rupie ``k`` (Hole resource ``20 + k``).
    ``rupies`` is ``JarRupieTypeGiven``: each rupie, the jar it comes from,
    and the count of another rupie that must be held first.
    """
    info = holes_info(source)
    jars = [
        {"jar": at, "bonus": said(text), "cost": None if at == 0 else round(50 * at**1.5 * 4.8 ** (at - 1))}
        for at, text in enumerate(info[JAR_BONUSES])
    ]
    collectibles = []
    for at, entry in enumerate(info[COLLECTIBLES]):
        name, value, _kind, text = (str(entry).split("|") + ["", "", "", ""])[:4]
        collectibles.append({"collectible": at, "name": said(name), "value": number(value), "bonus": said(text)})
    return {"jars": jars, "collectibles": collectibles, "rupies": RUPIES}


#: ``JarRupieTypeGiven``: rupie, the jar that gives it, and (held rupie, count)
#: needed first.
RUPIES = [
    {"rupie": 0, "jar": 0, "needs": None},
    {"rupie": 1, "jar": 0, "needs": [0, 100]},
    {"rupie": 2, "jar": 0, "needs": [1, 1000]},
    {"rupie": 3, "jar": 3, "needs": None},
    {"rupie": 4, "jar": 3, "needs": [3, 10000]},
    {"rupie": 5, "jar": 3, "needs": [4, 500000]},
    {"rupie": 6, "jar": 6, "needs": None},
    {"rupie": 7, "jar": 6, "needs": [6, 6000000]},
    {"rupie": 8, "jar": 6, "needs": [7, 50000000]},
    {"rupie": 10, "jar": 5, "needs": None},
    {"rupie": 11, "jar": 8, "needs": None},
    {"rupie": 9, "jar": 9, "needs": None},
]


def gambit_rows(source: Source) -> list[dict[str, Any]]:
    """The Gambit's bonuses and the points each needs (``GambitPtsREQ``:
    ``2000 + 1000 * (t + 1) * (1 + t / 5) * 1.26 ** t``)."""
    rows = []
    for at, entry in enumerate(holes_info(source)[GAMBIT_BONUSES]):
        value, grows, note, text = (str(entry).split("|") + ["", "", "", ""])[:4]
        rows.append({
            "bonus": at,
            "points": round(2000 + 1000 * (at + 1) * (1 + at / 5) * 1.26**at),
            "value": number(value),
            "grows": grows == "1",
            "text": said(text),
            "note": "" if note == "no" else said(note),
        })
    return rows


def bell_method_rows(source: Source) -> list[dict[str, Any]]:
    """The Bell's improvement methods and each one's base cost."""
    info = holes_info(source)
    return [
        {"method": at, "text": said(text), "baseCost": number(info[BELL_COSTS][at])}
        for at, text in enumerate(info[BELL_METHODS])
    ]
