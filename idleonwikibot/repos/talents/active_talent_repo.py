"""The attack moves."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talents.active_talent import ActiveTalent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The game's field names, and what this project calls them. The four left as
#: the game writes them are the ones nobody has worked out.
FIELDS = {
    "K": "K",
    "D": "D",
    "s": "s",
    "inputReq": "input_req",
    "cooldown": "cooldown",
    "castTime": "cast_time",
    "manaCost": "mana_cost",
    "AFKrange": "afk_range",
    "AFKtype": "afk_type",
    "AFKactivity": "afk_activity",
}


class ActiveTalentRepo(Repository[ActiveTalent]):
    """`scripts.CustomMaps`, keyed by the move's name.

    The section the fork calls `atkMoveMap`. It reads that way in the bundle --
    `nb.atkMoveMap = new l, nb.addAtkMoveDef("BLAH", {...})` -- and the extractor
    files it under the module that builds it, because `addAtkMoveDef` is one of
    the registering methods it already shims. This was recorded as "section not
    extracted in 1.19" for a while; the data has been there all along under
    another name.

    Read as data, not as text: splitting the section's *text* means a regular
    expression listing every punctuation character a move name might contain.
    """

    sections = ("scripts.CustomMaps",)
    place = Place("Talents")

    def build(self) -> None:
        moves: Any = self.section()
        if not isinstance(moves, dict):
            self.version.problem(
                f"scripts.CustomMaps is a {type(moves).__name__}, not the "
                f"name-to-move mapping this repository reads"
            )
            return
        for name, move in moves.items():
            fields = {ours: move[theirs] for theirs, ours in FIELDS.items() if theirs in move}
            missing = sorted(set(FIELDS) - set(move))
            if missing:
                self.version.problem(
                    f"Attack move {name!r} has no {', '.join(missing)}"
                )
            self.add(move_key(name), ActiveTalent(name=name, **fields))


def move_key(name: str) -> str:
    """The key a move is filed under, from the name either table spells it with.

    Both this section and ``TalentIconNames`` write a move's name with
    underscores for spaces, and `TalentRepo` joins the two by that name -- 92 of
    the 93 moves are a talent. Written once and used by both, because the join
    is exact and two ways of spelling a name break it:

    - **Underscores.** With them left in, 13 of the 93 match instead of 92, and
      a join that quietly finds a seventh of what is there looks like a correct
      join over a game that ships less than it does.
    - **Case.** The game writes every one of these names in capitals, but a
      talent's name reaches the join through `TalentDetail.name`, which is
      title-cased for display -- so ``FIST_OF_RAGE`` arrives as ``Fist Of
      Rage``. Upper-casing here costs nothing: all 93 of the game's own move
      names are already capitals, so no key this repository files under moves.
    """
    return str(name).replace("_", " ").strip().upper()
