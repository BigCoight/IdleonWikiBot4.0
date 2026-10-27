"""Game claims of world 7/coral reef: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

NO_MAP = game_claim(999, check=Check.SENTINEL, why="a value at or beyond this constant is the game's none; the check refuses a build whose field holds any other value there",
                       repo="idleonwikibot.repos.world_7.coral_reef.coral_reef_fish_repo:CoralReefFishRepo", field="map_id", sentinels=(999,))
