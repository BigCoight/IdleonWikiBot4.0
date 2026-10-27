"""What Mr Minehead's upgrades screen fills an upgrade's ``$`` with."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import Count


class MineheadUpgradeFill(Model):
    """One upgrade's ``$``, as the screen fills it.

    ``curve`` is the value as a curve of the upgrade's own level, ``unit`` what
    the screen writes after it (``x``, ``%``). ``words`` is the list the screen
    picks from by the level, from level 0 (``1.0 1.2 1.4 ... 8``), with
    ``unit`` after each. Neither where the number reads the player (their best
    hit) or follows a curve the notation does not write; ``readable`` is then
    False.

    ``sentence`` is the game's text where the screen writes the whole
    description itself: the text up to the first part that reads the player,
    ``$`` where ``words`` go and ``{`` where the upgrade's bonus goes.
    """

    #: The upgrade's own row in ``MineheadUPG``.
    row: Count
    curve: LevelCurve | None = None
    #: What the screen shows at ``$`` where it reads the player's own state, as its repository declares it.
    shows: str | None = None
    #: The Menagerie doubler that doubles this upgrade's bonus, by the game's name, where ``$`` reads one.
    doubled_by: str | None = None
    words: list[str] | None = None
    unit: str = ""
    sentence: str | None = None

    class Meta:
        match_on = "row"
        hide = ("row",)

    @property
    def readable(self) -> bool:
        return self.curve is not None or self.words is not None or self.sentence is not None

    def render(self) -> str:
        shown = self.curve.render() if self.curve else (" ".join(self.words) if self.words else "unread")
        return f"minehead upgrade {self.row}: {shown}{self.unit}"
