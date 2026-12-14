"""The Royal Armory upgrade some talents wait for before they can be made super."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import DisplayText


class SuperTalentUnlockRead(Model):
    """The ``super_talent_unlock`` record: the upgrade's place in ``ArmoryUpg``, and the bonus it must reach."""

    upgrade: int
    level: int


class SuperTalentUnlock(Model):
    """The upgrade, by its place in ``ArmoryUpg`` and its name, and the bonus it must reach."""

    upgrade: int
    upgrade_name: DisplayText
    level: int
