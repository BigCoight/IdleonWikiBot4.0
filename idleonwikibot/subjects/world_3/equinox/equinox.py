"""``Module:Equinox/data.json``: the Equinox's dream upgrades and challenges.

- **Upgrades** (`EquinoxUpgradeRepo`): each dream upgrade, in the game's order, with
  its text, what a level adds, and its most levels: its own (``max_level``),
  then the most after each dream cloud that raises it (``max_clouds``), the
  Gaming super bit that adds levels (``max_super_bit``, ``max_super_bit_levels``)
  and the summoning win bonus whose value adds to it (``max_win_bonus``, the
  game's text, its ``{`` the player's value).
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
from idleonwikibot.models._core.types import spaced
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)
from idleonwikibot.repos.world_3.equinox.equinox_bar_facts import EquinoxBarFacts
from idleonwikibot.repos.world_3.equinox.equinox_clouds.equinox_challenge_repo import (
    EquinoxChallengeRepo,
)
from idleonwikibot.repos.world_3.equinox.equinox_upgrade_repo import EquinoxUpgradeRepo
from idleonwikibot.repos.world_5.gaming.gaming_superbits.gaming_superbit import (
    GamingSuperbit,
)
from idleonwikibot.repos.world_6.summoning.summoning_win_bonus_repo import (
    SummoningWinBonusRepo,
)

#: The first challenge the game draws as a nightmare, counted from 1.
NIGHTMARES = pending(37)


class Equinox(Subject):
    """The Equinox's dream upgrades, its dreams and nightmares, and its bar."""

    place = Place("Equinox")

    upgrades = Table(
        EquinoxUpgradeRepo,
        key="name",
        fields=("upgrade", "added_per_level", "max_level", "max_clouds", "max_super_bit", "max_super_bit_levels",
                "max_win_bonus"),
        files={"upgrade_file": "Dream Upgrade {position}.png"},
    )
    dreams = Table("dream_challenges", key="number")
    nightmares = Table("nightmare_challenges", key="number")
    bar = Table(EquinoxBarFacts, key="upgrade_levels", fields=("fill_required",))

    def added_per_level(self, one: Any) -> float | None:
        """What a level adds, None where it adds nothing (its mark then stays unfilled)."""
        return one.bonus_per_level or None

    def max_clouds(self, one: Any) -> list[dict[str, int]] | None:
        """Each dream cloud that raises the most levels, with the most once it is completed (and every
        cloud before it in this list); None where no cloud does."""
        steps, most = [], int(one.max_level)
        for cloud, levels in one.max_clouds:
            most += levels
            steps.append({"cloud": cloud, "max": most})
        return steps or None

    def max_super_bit(self, one: Any) -> str | None:
        """The name of the Gaming super bit whose owning raises the most levels."""
        if not one.max_super_bit:
            return None
        bits = self.source.repo(GamingSuperbit).as_list
        index = one.max_super_bit[0]
        return spaced(bits[index].name, joined=True) if index < len(bits) else None

    def max_super_bit_levels(self, one: Any) -> int | None:
        return one.max_super_bit[1] if one.max_super_bit else None

    def max_win_bonus(self, one: Any) -> str | None:
        """The summoning win bonus whose value adds to the most, as the game words it."""
        if one.max_win_bonus is None:
            return None
        found = [bonus for bonus in self.source.repo(SummoningWinBonusRepo).as_list
                 if int(bonus.index) == one.max_win_bonus]
        return spaced(found[0].description) if found else None

    def challenges(self) -> list[dict[str, Any]]:
        """Every challenge with its place in the game's list, from 1, and the talent whose levels its
        cloud opens (`TalentBookRepo`'s ``dream <n>`` route), where one does."""
        talents = {book.reference: spaced(one.name) for one in self.source.repo(TalentBookRepo).as_list
                   for book in one.books if str(book.reference).startswith("dream ")}
        return [{"number": at, "challenge": one.challenge, "reward": one.reward, "talent": talents.get(f"dream {at}")}
                for at, one in enumerate(self.source.repo(EquinoxChallengeRepo).as_list, 1)]

    def dream_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] < NIGHTMARES]

    def nightmare_challenges(self) -> list[dict[str, Any]]:
        return [one for one in self.challenges() if one["number"] >= NIGHTMARES]
