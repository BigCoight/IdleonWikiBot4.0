"""The ``upgrade_caps`` code fact as a repository of one row."""

from __future__ import annotations

from idleonwikibot.facts.plumbing.rules.upgrade_caps import UPGRADE_CAPS
from idleonwikibot.models.plumbing.rules.upgrade_caps import UpgradeCaps
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.published import OneRowFacts


class UpgradeCapsFacts(OneRowFacts[UpgradeCaps]):
    """``upgrade_caps``, published as one row, ``upgrade_caps``: the caps the game puts on an
    upgrade's amount wherever its code reads one, and each upgrade system's doubler.
    """

    source_fact = UPGRADE_CAPS
    key = "upgrade_caps"
    place = Place("Rules")
