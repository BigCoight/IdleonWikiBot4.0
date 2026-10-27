"""One of the Jelly Operator's cells."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class JellyCell(Model):
    """A cell the player drags into the Jelly, with its base stats.

    The name, passive and special are the cell screen's own lists
    (``jelly_screen``); the damage and attack interval are ``MainAtkDMG`` and
    ``MainAtkCD``'s lists times their scales (``jelly_rules``); the shape is
    ``Research[49]``. All are indexed by the cell.

    **The game lists more cells than a player can own.** ``UnitsOwned`` counts
    the Cultivation upgrades and caps the count at ``JellyRules.cells_most``,
    and the screen offers cell ``index`` only below that count; ``obtainable``
    says which side of the cap a cell is on.
    """

    index: Count
    name: DisplayText
    #: Damage per attack before every bonus: ``damage_scale * damages[index]``.
    damage: Numeric
    #: Frames between attacks before every bonus, 60 a second:
    #: ``cooldown_scale * cooldowns[index]``.
    attack_frames: Numeric
    #: The effect on every cell while this one is in the Jelly, as the screen
    #: writes it after ``PASSIVE;``. ``None`` where the screen says ``None``;
    #: empty where its list stops short of this cell.
    passive: DisplayText
    #: What the cell does besides attacking. Empty where the screen writes
    #: ``_``. ``{`` marks where the Organelle's neighbour speed goes.
    special: DisplayText
    #: The slots the cell covers, as offsets from its core on the Jelly's
    #: grid, 18 slots wide: ``1`` is the slot to the right, ``18`` the one
    #: below.
    shape: list[int]
    obtainable: bool

    class Meta:
        match_on = "index"
        title = "name"
        hide = ("index",)

    @property
    def size(self) -> int:
        """How many slots the cell covers."""
        return len(self.shape)

    def render(self) -> str:
        return str(self.name)
