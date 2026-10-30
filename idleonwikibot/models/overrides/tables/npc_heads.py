"""The rows of ``overrides/tables/npc_heads``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class NpcHeadsNpc(OverrideRow):
    """A row of ``[[npc]]``."""

    name: str
    location: str | None = None
    birth_weight: float | str | None = None
    star_sign: str | None = None
    mothers_maiden_name: str | None = None
    note: str | None = None
    type: str | None = None


class NpcHeadsFile(OverrideFile):
    """``overrides/tables/npc_heads``."""

    stem: ClassVar[str] = "npc_heads"

    star_signs: list[str] = []
    maiden_names: list[str] = []
    birth_weight_min: int
    birth_weight_max: int
    npc: list[NpcHeadsNpc] = []
