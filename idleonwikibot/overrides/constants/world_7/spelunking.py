"""Game claims of world 7/spelunking: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

PAGES_COLUMN = game_claim(5, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
