"""One divinity god."""

from __future__ import annotations

from enum import StrEnum
from typing import ClassVar

from idleonwikibot.models._core.bonus_face import BonusFace, counted
from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import TermRead
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class GodReading(StrEnum):
    """What of a god a stat formula's term reads: its blessing (by its place), or the passive or major
    bonus it grants (by its bonus index)."""

    BLESSING = "blessing"
    PASSIVE = "passive"
    MAJOR = "major"


class DivinityGod(BonusCurved):
    """A god: its two bonuses, its blessing, and where it sits on the map.

    ``bonus_index`` points at another row of the same section, which is where
    the god's *major* and *passive* bonus text actually lives. **The pointer is
    kept and a broken one is reported.** Following it and copying the three
    values onto the row makes the section's own row for a god carry one god's
    name and another's bonuses.
    """

    name: DisplayText = at(0)
    major_bonus: DisplayText = at(1)
    passive_bonus: DisplayText = at(2)
    passive_max: Count = at(3)
    blessing_base_cost: Count = at(4)
    blessing_increment: Numeric = at(5)
    blessing_bonus: DisplayText = at(6)
    pre_unlock_message: DisplayText = at(7)
    x: Count = at(8)
    y: Count = at(9)
    link_x: Count = at(10)
    link_y: Count = at(11)
    hue_adjust: Count = at(12)
    #: The row of `GodsInfo` whose bonus text this god actually shows.
    bonus_index: Count = at(13)
    blessing_per_level: Count = at(14)

    class Meta:
        width = 15
        match_on = "name"
        #: The row's own bonus columns are what the god at ``bonus_index`` grants; a change reads
        #: under the god that grants it (``granted_*``).
        hide = ("bonus_index", "major_bonus", "passive_bonus", "passive_max")
        labels = {"granted_major": "Major bonus", "granted_passive": "Passive bonus", "granted_passive_max": "Passive max"}
        costs = (Cost(
            formula="{blessing_base_cost} * pow({blessing_increment}, L)", currency="{blessing_currency}",
            levels="blessing_max_level", label="Blessing cost per level",
        ),)

    def render(self) -> str:
        return str(self.name)

    #: The divinity level a passive is half grown at (``60 + level``).
    PASSIVE_HALF: ClassVar[int] = 60

    #: What linking to this god grants: the major bonus, the passive bonus and
    #: its maximum of row ``bonus_index``, which the game reads for this god
    #: (``Bonus_MAJOR`` and ``Bonus_Minor`` sum the gods whose ``GodsInfo[g][13]``
    #: is the bonus asked for; ``DivMinorBonus`` takes ``GodsInfo[GodsInfo[g][13]][3]``).
    #: Set by the repository, beside the row's own columns.
    granted_major: DisplayText | None = None
    granted_passive: DisplayText | None = None
    granted_passive_max: Count | None = None

    #: The passive this god grants at each divinity level: ``grantedPassiveMax ×
    #: level ÷ (60 + level)`` (``DivMinorBonus``). Set by the repository.
    passive_curve: LevelCurve | None = None

    #: The blessing at each blessing level: ``blessingPerLevel`` a level (``BlesssBonus``).
    blessing_curve: LevelCurve | None = None

    #: What the blessing is paid in, and the most level it is bought to before
    #: the bonuses that raise it (the ``divinity_blessings`` code fact). Set by
    #: the repository; None on a build read before the fact.
    blessing_currency: str | None = None
    blessing_max_level: int | None = None

    #: The bounds of the factor the game scales this god's blessing by, from
    #: the character's own skill efficiency (the ``divinity_blessing_scale``
    #: code fact): the blessing is ``blessingPerLevel × factor`` a level. None
    #: on a god whose blessing is not scaled. Set by the repository.
    blessing_scale_low: Numeric | None = None
    blessing_scale_high: Numeric | None = None

    def blessing_cost_at(self, level: int) -> float:
        """The blessing's next level at ``level``: ``baseCost × increment^level``."""
        return float(self.blessing_base_cost) * float(self.blessing_increment) ** level

    def other_curves(self) -> dict[str, LevelCurve | None]:
        """The curves of the row's other marks, by field."""
        return {
            "blessing_curve": LevelCurve.per_level(self.blessing_per_level),
        }

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A god's passive or blessing, by the words the term reads."""
        held = {str(self.granted_passive): self.passive_curve, str(self.blessing_bonus): self.blessing_curve}
        return BonusFace(name=str(self.name), text=text, curve=counted(held.get(text)))

    def term_read(self, reading: str) -> TermRead | None:
        """The god's words for the named bonus, found by its bonus index (a blessing is found by its place)."""
        words: str | None
        match GodReading(reading):
            case GodReading.BLESSING:
                words = self.blessing_bonus
            case GodReading.PASSIVE:
                words = self.granted_passive
            case GodReading.MAJOR:
                words = self.granted_major
        return TermRead(keys=[(self.bonus_index, None)], words=["" if words is None else str(words)])
