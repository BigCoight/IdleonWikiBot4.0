"""The least and most level of a Talent Book Library book, and what raises each.

``ArbitraryCode``'s ``"minBookLv"`` and ``"maxBookLv"``::

    minBookLv: round(101 + 5 * GemItemsPurchased[113] + (GetBribeBonus("18") + Atoms[7]))
    maxBookLv: round(125 + Sailing("ArtifactBonus", 21) + Summoning("WinBonus", 19) + 10 * min(Atoms[7], 1)
                     + (min(5, max(0, 5 * AchieveStatus(145))) + SaltLick(4) + TaskShopDesc[2][2][11] * Tasks[2][2][2]))

and the Summoning winner bonus the most reads, ``WinBonus``'s arm for it::

    3.5 * SummWinBonus[19] * (1 + Ninja("PristineBon", 8) / 100) * (1 + 10 * GemItemsPurchased[11] / 100)
        * (1 + (Sailing("ArtifactBonus", 32) + min(10, Tasks[2][5][4]) + AchieveStatus(379) + AchieveStatus(373)
                + GetSetBonus("GODSHARD_SET") + 50 * Thingies("Have_ban_i")) / 100)
"""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Terms
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug, rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

INDEX = Int()

#: ``minBookLv``: a base, gem purchases, a bribe and an atom.
LEAST = (
    '$_ == "minBookLv" ? round(GemItemsPurchased[$least_gem] * $least_gem_each + GetBribeBonus($bribe)'
    " + Atoms[$least_atom] + $least_base) : $_"
)

#: ``maxBookLv``: a base, a merit, an atom, an artifact, the Salt Lick, a winner bonus and an achievement.
MOST = (
    '$_ == "maxBookLv" ? round(CustomLists.h.TaskShopDesc[$shop][$row][$_] * Tasks[$_][$_][$_]'
    " + min(Atoms[$most_atom], 1) * $atom_each + Sailing(\"ArtifactBonus\", $most_artifact, 0) + SaltLick($salt)"
    " + Summoning(\"WinBonus\", $winner, 0) + min($achievement_most, max(0, AchieveStatus($achievement) * $achievement_each))"
    " + $most_base) : $_"
)

#: The winner bonus ``maxBookLv`` reads: its multipliers, the last a sum of sources.
WINNER = (
    "$winner == $t ? (Ninja(\"PristineBon\", $charm, 0) / 100 + 1) * ($sources / 100 + 1)"
    " * (GemItemsPurchased[$win_gem] * $win_gem_each / 100 + 1) * DNSM.h.SummWinBonus[$t] * $times : $_"
)

#: The winner bonus's sources, in the code's order.
SOURCES = Terms(kinds=(
    ('Sailing("ArtifactBonus", $artifact, 0)', {"artifact": INDEX}),
    ("min($merit_most, Tasks[$_][$merit_shop][$merit_row])",
     {"merit_most": Number(), "merit_shop": INDEX, "merit_row": INDEX}),
    ("AchieveStatus($achievement)", {"achievement": INDEX}),
    ('GetSetBonus($set, "Bonus", 0, 0)', {"set": Text()}),
    ("Thingies($bundle, 0, 0) * $bundle_each", {"bundle": Text(), "bundle_each": Number()}),
))


def _one(terms: Sequence[dict[str, Json]], kind: int) -> dict[str, Json]:
    found = [one for one in terms if one["kind"] == kind]
    exactly_one(found, f"the winner bonus's source of kind {kind}")
    return found[0]


def _record(v: dict[str, Json]) -> Record:
    """The two formulas and the winner bonus the most reads."""
    terms = rows(v, "sources", "terms")
    merit, sailed, sets, bundle = _one(terms, 1), _one(terms, 0), _one(terms, 3), _one(terms, 4)
    return {
        "least": {"base": v["least_base"], "gem_each": v["least_gem_each"], "gem": v["least_gem"],
                  "bribe": int(dug(v, str, "bribe")), "atom": v["least_atom"]},
        "most": {"base": v["most_base"], "artifact": v["most_artifact"], "winner": v["winner"],
                 "atom_each": v["atom_each"], "atom": v["most_atom"], "achievement_most": v["achievement_most"],
                 "achievement_each": v["achievement_each"], "achievement": v["achievement"], "salt": v["salt"],
                 "merit": [v["shop"], v["row"]]},
        "winner": {"bonus": v["winner"], "times": v["times"], "charm": v["charm"], "gem_each": v["win_gem_each"],
                   "gem": v["win_gem"], "artifact": sailed["artifact"], "merit_most": merit["merit_most"],
                   "merit": [merit["merit_shop"], merit["merit_row"]],
                   "achievements": [one["achievement"] for one in terms if one["kind"] == 2],
                   "set": sets["set"], "bundle_each": bundle["bundle_each"],
                   "bundle": str(bundle["bundle"]).removeprefix("Have_ban_")},
    }


class BookLeast(Model):
    """``base + gem_each * <gem purchase gem>`` + bribe ``bribe`` + atom ``atom``'s level."""

    base: float
    gem_each: float
    gem: int
    bribe: int
    atom: int


class BookMost(Model):
    """``base`` + artifact ``artifact`` + winner bonus ``winner`` + ``atom_each`` once atom ``atom`` is
    levelled + ``achievement_each`` for achievement ``achievement`` (at most ``achievement_most``) +
    Salt Lick ``salt`` + merit ``merit`` (``[shop, row]``) at its level."""

    base: float
    artifact: int
    winner: int
    atom_each: float
    atom: int
    achievement_most: float
    achievement_each: float
    achievement: int
    salt: int
    merit: list[int]


class WinnerMultipliers(Model):
    """Winner bonus ``bonus``: ``times`` its battles' sum, times ``1 + charm`` (Pristine Charm ``charm``),
    ``1 + gem_each * <gem purchase gem>``, and one plus the sum of artifact ``artifact``, merit ``merit``
    up to ``merit_most``, achievements ``achievements``, set ``set``'s bonus and ``bundle_each`` with
    bundle ``bundle``, each in hundredths."""

    bonus: int
    times: float
    charm: int
    gem_each: float
    gem: int
    artifact: int
    merit_most: float
    merit: list[int]
    achievements: list[int]
    set: str
    bundle_each: float
    bundle: str


class TalentBookLevelsRecord(Model):
    """The ``talent_book_levels`` record."""

    least: BookLeast
    most: BookMost
    winner: WinnerMultipliers


TALENT_BOOK_LEVELS = Fact(
    name="talent_book_levels",
    at=WHOLE_FILE,
    about="the least and most Talent Book Library level, each source raising them, and the winner bonus's multipliers",
    read=Pieces(
        (LEAST, MOST, WINNER),
        holes={
            "least_gem": INDEX, "least_gem_each": Number(), "bribe": Text(), "least_atom": INDEX,
            "least_base": Number(), "shop": INDEX, "row": INDEX, "most_atom": INDEX,
            "atom_each": Number(), "most_artifact": INDEX, "salt": INDEX, "winner": INDEX,
            "achievement_most": Number(), "achievement": INDEX, "achievement_each": Number(),
            "most_base": Number(), "t": Code(), "charm": INDEX, "sources": SOURCES, "win_gem": INDEX,
            "win_gem_each": Number(), "times": Number(),
        },
        anchor=(Literal("minBookLv"), Literal("PristineBon")),
        record=_record,
    ),
    gives=TalentBookLevelsRecord,
    place=Place("Talent Book Library"),
)
