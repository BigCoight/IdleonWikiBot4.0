"""The Limited Specials' History, on their own article."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar

from idleonwikibot.core.wiki.history.subject import Claim, HistorySubject


class LimitedSpecialsHistory(HistorySubject):
    """The slots rotate every patch and are most of the shop's changes, so they are not on the Gem Shop's article."""

    claims: ClassVar[Mapping[str, Claim]] = {
        "GemShopItemRepo": Claim(title="Gem Shop/Limited Specials", prefix="Usables/Limited Specials/")}
