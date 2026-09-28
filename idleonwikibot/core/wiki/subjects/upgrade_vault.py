"""``Module:UpgradeVault/data.json``: the Upgrade Vault's upgrades.

- **Upgrades** (`UpgradeVaultRepo`): each upgrade in the game's order, with its
  text, amount per level, highest level, and the upgrades it needs bought first.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.misc.upgrades.upgrade_vault_repo import UpgradeVaultRepo


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def upgrade_vault_data(source: Source, version: str) -> DataPage:
    """The Upgrade Vault's upgrades."""
    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "upgrades": [
            {
                "name": said(one.name),
                "text": said(one.description),
                "perLevel": one.value,
                "maxLevel": one.max_level,
                "requires": one.unlock_requirement,
            }
            for one in source.repo(UpgradeVaultRepo).as_list
        ],
    }
    return DataPage(
        title="Module:UpgradeVault/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="UpgradeVault-data.json",
    )
