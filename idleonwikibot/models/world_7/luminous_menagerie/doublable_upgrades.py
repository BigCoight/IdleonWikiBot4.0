"""The upgrades of one system a Menagerie doubler can be put on."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class DoublableUpgrades(Model):
    """One upgrade system's rows its doubler can be put on; the screen shuts the doubler off every other."""

    #: The ``MenagerieStuff`` branch counting the doublers owned.
    doubler: str
    rows: list[int]
