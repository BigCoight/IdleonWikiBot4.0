"""``Module:Equinox/data.json``: the Equinox's dream upgrades and challenges.

- **Upgrades** (`EquinoxUpgradeRepo`): each dream upgrade, in the game's order, with
  its text, its highest level before dream clouds raise it, and what a level adds.
  The Equinox font draws ``{`` as a plus sign; ``}`` is the level times what a
  level adds, where it adds anything.
- **Dreams** and **Nightmares** (`EquinoxChallengeRepo`): every dream cloud
  challenge, in the game's order, with its reward. The game keeps dreams and
  nightmares in one list and draws the challenges from position 37 on in its
  nightmare font; the tables split them there.
- **The bar** (`EquinoxBarFacts`): what the Equinox bar takes to fill, by the
  upgrade levels bought, from the game's ``BarFillReq``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.equinox.equinox_bar_facts import EquinoxBarFacts
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.equinox.equinox_upgrade_repo import EquinoxUpgradeRepo

#: The first challenge the game draws as a nightmare, counted from 1.
NIGHTMARES = 37


class Equinox(Subject):
    """The Equinox's dream upgrades, its dreams and nightmares, and its bar."""

    upgrades = Table(
        EquinoxUpgradeRepo,
        key="name",
        fields=("upgrade", "added_per_level"),
        files={"upgrade_file": "Dream Upgrade {position}.png"},
    )
    dreams = Table("dream_challenges", key="number")
    nightmares = Table("nightmare_challenges", key="number")
    bar = Table(EquinoxBarFacts, key="upgrade_levels", fields=("fill_required",))

    def added_per_level(self, one: Any) -> float | None:
        """What a level adds, None where it adds nothing (its mark then stays unfilled)."""
        return one.bonus_per_level or None

    def challenges(self) -> list[dict[str, Any]]:
        """Every challenge with its place in the game's list, from 1."""
        return [{"number": at, "challenge": one.challenge, "reward": one.reward}
                for at, one in enumerate(self.source.repo(EquinoxChallengeRepo).as_list, 1)]

    def dream_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] < NIGHTMARES]

    def nightmare_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] >= NIGHTMARES]
