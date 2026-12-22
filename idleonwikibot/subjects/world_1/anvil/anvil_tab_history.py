"""Each anvil tab's History, on its article."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar

from idleonwikibot.core.wiki.history.subject import Claim, HistorySubject


class AnvilTabHistory(HistorySubject):
    """A recipe is on its tab's article, and where it drops too (that tab counts from 0)."""

    claims: ClassVar[Mapping[str, Claim]] = {
        "AnvilRecipeRepo": Claim(title="Smithing/Anvil Tab {tab}"),
        "AnvilRecipeSourceRepo": Claim(title="Smithing/Anvil Tab {tab+1}"),
    }
