"""Game claims of account/pets: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

NOT_FOR_SALE = game_claim(9999, check=Check.SENTINEL, why="a value at or beyond this constant is the game's none; the check refuses a build whose field holds any other value there",
                       repo="idleonwikibot.repos.account.pets.companion_repo:CompanionRepo", field="upgrade_cost", sentinels=(9999,))
