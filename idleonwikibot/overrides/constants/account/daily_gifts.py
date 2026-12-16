"""Daily Gifts values the game holds in code that no read reaches yet."""

from __future__ import annotations

from idleonwikibot.overrides.constants import Check, game_claim

#: The nametag copies at which `RewardOdds` moves a set's nametag odds to its rarest reward
#: (`Spelunk[17][n] >= 5`).
NAMETAG_COPIES = game_claim(5, check=Check.REPOSITORY, why="the repository records a problem when the rule does not move the nametag's odds at this many copies")
