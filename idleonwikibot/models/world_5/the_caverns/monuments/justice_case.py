"""A case brought to the Justice monument."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class JusticeCase(Model):
    """One case of the Justice monument: who brings it, and what each verdict does.

    `HolesInfo[62]`, one ``|``-separated string per case, with the speaker's
    name from `HolesInfo[63]`. The effects are ``.``-separated letter and
    amount pairs (``c-1.h2``): ``JusticeAccept`` reads the approve field and
    ``JusticeReject`` the reject field, a letter at a time. A letter in
    :attr:`scaled_currencies` has its amount multiplied by
    ``ceil((case_number + 1) / 5)``. :attr:`approve_check` names the currency
    the game checks the player holds enough of before allowing approval
    (``coincheck``, ``popcheck``, ``chestcheck``, ``dismisscheck``), or ``no``.
    """

    #: The position in `HolesInfo[62]`, from 0.
    index: Count
    #: Field 0: which of `HolesInfo[63]` brings the case.
    npc_index: Count
    #: `HolesInfo[63][npc_index]`, or `None` past the end of that list.
    npc: DisplayText | None
    #: Field 1. ``{`` and ``}`` are filled with the amounts.
    text: DisplayText
    #: Field 2, as the game writes it.
    approve_effects: str
    #: Field 3, as the game writes it.
    reject_effects: str
    #: Field 4: the letters whose amounts scale with the case number.
    scaled_currencies: str
    #: Field 5.
    approve_check: str

    class Meta:
        match_on = "index"
        hide = ("index", "npc_index")

    def render(self) -> str:
        return str(self.text)
