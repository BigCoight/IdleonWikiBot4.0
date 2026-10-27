"""Game claims of talents: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

PER_CLASS = game_claim(15, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
PER_SPECIAL = game_claim(13, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
SPECIAL_TABS = game_claim(5, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
