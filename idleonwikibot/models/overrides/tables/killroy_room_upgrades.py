"""The rows of ``overrides/tables/killroy_room_upgrades``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class KillroyRoomUpgradesUpgrade(OverrideRow):
    """A row of ``[[upgrade]]``."""

    slot: int
    name: str
    picture: str


class KillroyRoomUpgradesTerm(OverrideRow):
    """A row of ``[[term]]``."""

    term: str
    symbol: str
    means: str
    run_at: int


class KillroyRoomUpgradesFile(OverrideFile):
    """``overrides/tables/killroy_room_upgrades``."""

    stem: ClassVar[str] = "killroy_room_upgrades"

    upgrade: list[KillroyRoomUpgradesUpgrade] = []
    term: list[KillroyRoomUpgradesTerm] = []
