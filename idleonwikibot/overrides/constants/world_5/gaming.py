"""Game claims of world 5/gaming: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

UNBUYABLE = game_claim(150, check=Check.SENTINEL, why="a value at or beyond this constant is the game's none; the check refuses a build whose field holds any other value there",
                       repo="idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit_repo:GamingSuperbitRepo", field="cost_exponent", sentinels=(150,))
