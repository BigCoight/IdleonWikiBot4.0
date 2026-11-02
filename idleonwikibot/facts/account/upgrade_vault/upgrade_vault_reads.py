"""Where the game's code reads each vault upgrade's bonus, and the expression around each read.

A bonus is read as ``Summoning("VaultUpgBonus", n, 0)``. The vault's own screen
reads the upgrade it is drawing by a computed index; every other read names its
upgrade, so an upgrade no read names has no effect. A computed read outside one
place could read any upgrade, and refuses.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Code
from idleonwikibot.facts.shapes.values import rows, table
from idleonwikibot.facts.shapes.written import Expression
from idleonwikibot.models.account.upgrade_vault.upgrade_vault_reads import (
    UpgradeVaultReads,
)
from idleonwikibot.repos._core.places import Place


def _reads(groups: Json) -> Record:
    """The reads by upgrade, and the one place holding the computed ones."""
    reads: dict[str, list[str]] = {}
    computed: set[str] = set()
    for place, found in table(groups).items():
        for one in rows(found):
            upgrade = str(one["upgrade"])
            if upgrade.isdigit():
                reads.setdefault(upgrade, []).append(str(one["expression"]))
            else:
                computed.add(place)
    if len(computed) != 1:
        raise FactNotFound(f"vault upgrades read by a computed index in {sorted(computed) or 'no place'}, not one screen")
    ordered: dict[str, Json] = {key: list(reads[key]) for key in sorted(reads, key=int)}
    return {"reads": ordered, "screen": computed.pop()}


UPGRADE_VAULT_READS = Fact(
    name="upgrade_vault_reads",
    at=WHOLE_FILE,
    about="where the code reads each vault upgrade's bonus",
    read=Collect(
        'Summoning("VaultUpgBonus", $upgrade, 0)',
        holes={"upgrade": Code()},
        anchor=Literal("VaultUpgBonus"),
        by=Method(),
        whole=("expression", Expression()),
        record=_reads,
    ),
    gives=UpgradeVaultReads,
    place=Place("Upgrade Vault"),
)
