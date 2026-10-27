"""Game claims of world 2/bonus ballot: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

WIDTH = game_claim(3, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
