"""Game claims of account/gem shop: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

UNLIMITED = game_claim(100000, check=Check.SENTINEL, why="a value at or beyond this constant is the game's none; the check refuses a build whose field holds any other value there",
                       repo="idleonwikibot.repos.account.gem_shop.gem_shop_item_repo:GemShopItemRepo", field="max_purchases", sentinels=(100000,))
