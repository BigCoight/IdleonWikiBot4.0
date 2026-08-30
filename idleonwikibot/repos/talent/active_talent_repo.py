"""The attack moves."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talent.active_talent import ActiveTalent
from idleonwikibot.repos.base import Repository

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
    category = "Talents"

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
            self.add(str(name).replace("_", " ").strip(), ActiveTalent(name=name, **fields))
