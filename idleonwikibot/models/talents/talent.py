"""One talent, and everything the game's three talent tables say about it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.term_row import KeyedById
from idleonwikibot.models._core.types import DisplayText
from idleonwikibot.models.talents.active_talent import ActiveTalent
from idleonwikibot.models.talents.talent_detail import TalentDetail


class Talent(Model, KeyedById):
    """A talent: its own row, its attack move, and its enhancement.

    **Three tables describe a talent and they key it three different ways** --
    by position in the talent table, by the move's name in the attack-move
    table, by the talent's id in the enhancement table -- so a reader wanting
    the whole of one looks it up three times, in three files, under three kinds
    of key.

    Each of the three is still published on its own. This carries them together
    for a reader who wants the whole of a talent, and each part is embedded
    whole rather than flattened, so a field never has to be traced back to which
    table it came from.
    """

    #: The number the game uses everywhere, and the number in `UISkillIcon<n>.png`.
    id: int
    #: Taken from the detail row, which has already spelled it. **Not
    #: re-derived**: title-casing here would undo the six corrections that row
    #: carries.
    name: str

    #: The talent table's own row: description and bonus line.
    detail: TalentDetail

    #: The attack move, where this talent is one. Present on 92 of the 680, and
    #: `None` is the ordinary case rather than a failure to join: most talents
    #: are passive and the game defines no move for them.
    active: ActiveTalent | None = None

    #: What the talent's enhancement does, on the eleven the game ships one for.
    enhancement: DisplayText = ""
    #: Whether the Talent Book Library carries a book for it: the library says
    #: "This Book is not Available" for the ids `RANDOlist[16]` lists.
    library_book: bool | None = None
    #: For an attack move, whether it can be used inside a dungeon: the hotbar
    #: greys out every attack `RANDOlist[43]` does not list. `None` for a
    #: talent with no move.
    usable_in_dungeons: bool | None = None

    class Meta:
        match_on = "name"
        # Keyed by the talent's number, and the game gives it a name. 680 rows
        # were headed `225` over a row reading `Castle Convene`.
        title = "name"
        #: The talent table's own columns, carried in from `TalentDetailRepo`.
        #: They are the talent -- its description, its bonus, its two scalings
        #: -- so they are written on the talent rather than under `Detail`.
        lift = ("detail",)
        #: A page heading a block `Detonation` can draw the talent's icon beside
        #: it and link its page. Declared here, on the talent itself, so it
        #: holds wherever a talent is held -- inside a tree's tab as much as in
        #: `TalentRepo`'s own rows.
        drawn = "Talent"
        hide = ("id",)

    def render(self) -> str:
        return self.name

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A talent's curve, and the second its `}` reads."""
        return BonusFace(name=str(self.name), text=text, curve=counted(self.detail.bonus_curve),
                         second_curve=counted(self.detail.second_curve))


    def term_text(self, slot: int | None) -> str:
        """The words a stat formula's term reads of the talent: its description."""
        return str(self.detail.description)
