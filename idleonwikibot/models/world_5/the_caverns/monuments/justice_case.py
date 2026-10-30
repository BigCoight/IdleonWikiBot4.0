"""A case brought to the Justice monument."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_5.the_caverns.monuments.justice_rule import (
    JusticeAppearance,
    JusticeChange,
    JusticeTest,
)

#: What a verdict's field writes for no effect.
NO_EFFECT = "_"


class JusticeEffect(Model):
    """One effect of a verdict: a currency (a letter) and its amount, scaled by the case's number where the
    case scales it (``ceil((case + 1) / 5)`` when it is heard)."""

    currency: str
    amount: Numeric
    scaled: bool


class JusticeCase(Model):
    """One case of the Justice monument: who brings it, and what each verdict does.

    ``HolesInfo``'s ``JusticeCases``, one ``|``-separated string per case. The effects are ``.``-separated
    letter and amount pairs (``c-1.h2``): ``JusticeAccept`` reads the approve field and ``JusticeReject`` the
    reject field, a letter at a time. A letter in :attr:`scaled_currencies` has its amount multiplied by
    ``ceil((case_number + 1) / 5)``. :attr:`approve_check` names the currency the game checks the player holds
    enough of before allowing approval (``coincheck``, ``popcheck``, ``chestcheck``, ``dismisscheck``), or ``no``.
    """

    #: The position in ``JusticeCases``, from 0.
    index: Count
    #: Which of ``Justice_EnemyName`` brings the case.
    npc_index: Count = column(0)
    #: ``{`` and ``}`` are filled with the amounts.
    text: DisplayText = column(1)
    approve_effects: str = column(2)
    reject_effects: str = column(3)
    #: The letters whose amounts scale with the case number.
    scaled_currencies: str = column(4)
    approve_check: str = column(5)

    class Meta:
        match_on = "index"
        hide = ("index", "npc_index")

    def effects(self, field: str) -> list[JusticeEffect]:
        """A verdict's effects as the game writes them (``c-1.h2``), one per letter."""
        return [JusticeEffect(currency=part[0], amount=float(part[1:]), scaled=part[0] in self.scaled_currencies)
                for part in field.split(".") if part not in ("", NO_EFFECT)]

    def derived(self) -> dict[str, object]:
        """Each verdict's effects, read from its field."""
        return {"approve": self.effects(self.approve_effects), "reject": self.effects(self.reject_effects)}

    def render(self) -> str:
        return str(self.text)


class JusticeSpeaker(Model):
    """One of ``Justice_EnemyName``: a name a case's speaker is read by."""

    index: Count
    name: DisplayText

    class Meta:
        hide = ("index",)


class JusticeCaseRow(JusticeCase):
    """A case with its speaker's name and how the picker treats it."""

    npc: DisplayText | None = None
    appears: list[JusticeAppearance] | None = None
    redrawn: list[list[JusticeTest]] | None = None
    changes: list[JusticeChange] | None = None
