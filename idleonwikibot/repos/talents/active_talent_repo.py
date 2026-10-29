"""The attack moves."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.plain_values import Record
from idleonwikibot.models.talents.active_talent import ActiveTalent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place

#: The game's field names, and what this project calls them. The four left as
#: the game writes them are the ones nobody has worked out.
FIELDS = ("K", "D", "s", "inputReq", "cooldown", "castTime", "manaCost", "AFKrange", "AFKtype", "AFKactivity")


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

    moves = KeyedSection(Record, "scripts.CustomMaps")
    place = Place("Talents")

    def build(self) -> None:
        for name, held in self.moves.items():
            move = held.values
            missing = sorted(set(FIELDS) - set(move))
            if missing:
                self.version.problem(
                    f"Attack move {name!r} has no {', '.join(missing)}"
                )
            read: dict[str, Json] = {"name": name, **{key: value for key, value in move.items() if key in FIELDS}}
            talent = ActiveTalent.from_entry(read)
            self.add(move_key(talent.name), talent)


def move_key(name: str) -> str:
    """The key a move is filed under: its name, as read, in capitals.

    `TalentRepo` joins this repository to `TalentDetailRepo` by name -- 92 of the 93
    moves are a talent -- so both sides file under this one key. Both names arrive
    spaced by the model layer: an `ActiveTalent`'s name is a `DisplayText`, and a
    `TalentDetail`'s is title-cased by `titlecase`, which spaces it first. What is
    left is the case: the game writes every move name in capitals and the detail's
    name is title-cased for display (``FIST_OF_RAGE`` arrives as ``Fist Of Rage``),
    so the key is upper-cased.
    """
    return name.upper()
