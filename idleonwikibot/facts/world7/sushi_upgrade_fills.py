"""What the Sushi Station's Upgrades screen fills each upgrade's ``$`` with.

The screen draws an upgrade's text with ``{`` its bonus (so much per level) and
``}`` one plus that in hundredths, and then fills ``$`` row by row, by the
upgrade's own row in ``SushiUPG``::

    D.contains("2 3 4 5 9 10 11 12".split(" "), ROW) && (DT1 = replace(DT1, "$", ...)),
    ...
    6 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(SushiStuff("MaxCookTier", 0, 0) + 1))),
    36 == asNumber(ROW) && (DT1 = replace(DT1, "$", "" + Math.round(1e4 * (1 - 1 / (1 + SushiStuff("UpgradeQTY", 36, 0) / 100))) / 100)),

where ``ROW`` is ``Research[32][slot]``, the upgrade's row. The screen is read
by :func:`core.extract.screen_fills.read_screen_fills`, which the Jelly
Operator's upgrades screen shares; the record holds, per row, the expression
the screen puts at ``$`` (`repos.world7.sushi_upgrade_fills_repo` runs them).

**What an expression stands for is not decided here**: some read only the
upgrade's level, some the station's state. A row the screen does not fill
has no entry, and its ``$`` is not a number the game draws.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.screen_fills import read_screen_fills
from idleonwikibot.models.base import Model

#: The list the screen draws its upgrades from.
UPGRADES = "SushiUPG"


def _read(code: str) -> Record:
    """The record from the bundle's text; see :func:`read_sushi_upgrade_fills`."""
    return read_screen_fills(code, UPGRADES)


def read_sushi_upgrade_fills(root: Node, source: bytes) -> Record:
    """``{"dollar": {row: expression}}``: what the screen puts at each upgrade's ``$``.

    Raises:
        FactNotFound: If the screen's fills are not in the build once, or not
            the shape above.
    """
    return _read(text_of(root, source))


class SushiUpgradeFillsRecord(Model):
    """The ``sushi_upgrade_fills`` record."""

    dollar: dict[str, str]


SUSHI_UPGRADE_FILLS = Fact(
    name="sushi_upgrade_fills",
    at=WHOLE_FILE,
    about="what the Sushi Station's Upgrades screen fills each upgrade's $ with",
    read=read_sushi_upgrade_fills,
    gives=SushiUpgradeFillsRecord,
)
