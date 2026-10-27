"""Game claims of account/achievements: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

PER_WORLD = game_claim(70, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
