"""Game claims of world 5/the caverns: each a value the build holds that no read reaches yet,
with the check that refuses a build contradicting it."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

PAIR = game_claim(2, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
#: The flag the game writes in a Gambit bonus's description where the bonus is one the player
#: taps to choose: the Gambit screen tests the description with `indexOf` for it.
GAMBIT_CHOOSABLE_MARK = game_claim("梦", check=Check.REPOSITORY, why="the repository records a problem when no bonus of a build carries it")
GAMBIT_BONUS_FIELDS = game_claim(4, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
JAR_COLLECTIBLE_FIELDS = game_claim(4, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
JUSTICE_CASE_FIELDS = game_claim(6, check=Check.REPOSITORY, why="the repository records a problem when a build does not have this width, count or kind")
