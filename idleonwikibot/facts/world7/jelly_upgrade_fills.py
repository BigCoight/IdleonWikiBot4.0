"""What the Jelly Operator's upgrades screen fills each upgrade's ``$`` with.

The screen draws its upgrades the way the Sushi Station's does (``JellyUPG``,
listed through ``Research[44]``), so it is read by
:func:`core.extract.screen_fills.read_screen_fills`. Its ``$`` fills are of
both kinds: the upgrade's own level (``VirusesAllowed``, ``1 + UpgradeQTY(17)``,
the discount ``100 * (1 - 1 / (1 + UpgradeQTY(34) / 100))``) and the operation's
state (slots left to buy, the EXP and Bloodcell multipliers, the daily
Bloodcells). `repos.world7.jelly_upgrade_fill_repo` tells them apart by running them.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.screen_fills import read_screen_fills
from idleonwikibot.models.base import Model

#: The list the screen draws its upgrades from.
UPGRADES = "JellyUPG"


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_jelly_upgrade_fills`."""
    return read_screen_fills(code, UPGRADES)


def read_jelly_upgrade_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {row: expression}}``: what the screen puts at each upgrade's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the build once.
    """
    return _read(text_of(root, source))


class JellyUpgradeFillsRecord(Model):
    """The ``jelly_upgrade_fills`` record."""

    dollar: dict[str, str]


JELLY_UPGRADE_FILLS = Fact(
    name="jelly_upgrade_fills",
    at=WHOLE_FILE,
    about="what the Jelly Operator's upgrades screen fills each upgrade's $ with",
    read=read_jelly_upgrade_fills,
    gives=JellyUpgradeFillsRecord,
)
