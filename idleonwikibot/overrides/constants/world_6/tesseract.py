"""Game claims of world 6/tesseract: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

NO_HIGHEST_LEVEL = game_claim(999999, check=Check.SENTINEL, why="a value at or beyond this constant is the game's none; the check refuses a build whose field holds any other value there",
                       repo="idleonwikibot.repos.world_6.tesseract.tesseract_upgrade_repo:TesseractUpgradeRepo", field="max_level", sentinels=(999999,))
