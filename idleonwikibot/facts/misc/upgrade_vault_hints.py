"""The Upgrade Vault's hints: the line the screen writes under an upgrade when it is tapped.

The hints are in no list. The screen sets ``this._DT1`` to ``"none"``, tests
the tapped upgrade's row of ``UpgradeVault`` (``this._GenINFO[166]``, set to the
row it draws: ``n + this._GenINFO[160]``) in a run of conditionals, each arm
setting ``this._DT1`` to a hint, and draws ``this._DT1`` when it is not
``"none"``::

    this._DT1 = "none", ..., 1 == this._GenINFO[166] && (this._DT1 = "These_talent_points..."),
    6 == this._GenINFO[166] ? this._DT1 = "..." : 10 == this._GenINFO[166] && (...), ...

- **An arm may test several rows** (``14 == X || 20 == X || 27 == X``): each
  gets the arm's hint.
- **An arm may test the player's class** inside: that row has one hint per
  class, in the order the arm tests them (Beginner, Warrior, Archer, Mage).
- **An arm giving** ``"filler"`` gives no hint.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import Arms
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class UpgradeVaultHintsRecord(Model):
    """The ``upgrade_vault_hints`` record: each row's hints, keyed by its row as text."""

    hints: dict[str, list[str]]


#: The Upgrade Vault screen's hint under a tapped upgrade.
UPGRADE_VAULT_HINTS = Fact(
    name="upgrade_vault_hints",
    at=WHOLE_FILE,
    about="the Upgrade Vault's hints, the line its screen writes under a tapped upgrade",
    read=Pieces(
        anchor=Literal("These_talent_points_are_just_for_the_1st_Tab."),
        # The screen clears its text, sets it by the tapped row, then tests it was set.
        pieces=('this._DT1 = "none", $$$hints, this._DT1 != "none"',),
        holes={"hints": Arms("this._GenINFO[166]", "this._DT1", skip="filler")},
    ),
    gives=UpgradeVaultHintsRecord,
    place=Place("Upgrade Vault"),
)
