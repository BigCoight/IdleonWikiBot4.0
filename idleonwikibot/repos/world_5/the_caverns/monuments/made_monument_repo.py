"""The monuments the build has made, each with its unlocks by hours and its rewards with value, curve,
first wave (`MonumentRewardWaveFacts`) and how each stacks in the stats it feeds (`StatBonusRepo`)."""

from __future__ import annotations

import re

from idleonwikibot.models._core.types import shipped
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus
from idleonwikibot.models.world_5.the_caverns.monuments.made_monument import (
    MadeMonument,
    MonumentRewardLine,
    MonumentUnlockLine,
    RewardStacking,
)
from idleonwikibot.models.world_5.the_caverns.monuments.monument import Monument
from idleonwikibot.models.world_5.the_caverns.monuments.monument_reward import (
    MonumentReward,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_repo import MonumentRepo
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_repo import (
    MonumentRewardRepo,
)
from idleonwikibot.repos.world_5.the_caverns.monuments.monument_reward_wave_facts import (
    MonumentRewardWaveFacts,
)

#: What the game writes in every slot of a monument it has not made yet.
UNMADE = re.compile(r"Monument \d+")
#: The rule a monument's rewards are worked in, which reads its own reward (the Bonuses Multi) for the others.
MONUMENT_RULE = "Holes.MonumentROGbonuses"
SELF_READ = re.compile(r"^Holes\('MonumentROGbonuses', [^,]+, (\d+)\)$")


def made(monuments: list[Monument]) -> list[Monument]:
    """The monuments the build has made, in the game's order: those whose rewards are not all the
    placeholder text of an empty slot."""
    return [one for one in monuments if any(not UNMADE.fullmatch(reward.description) for reward in one.rewards)]


class MadeMonumentRepo(Repository[MadeMonument]):
    """Each made monument, keyed by its name: its unlocks by hours (an unlock past the list of hours has
    none and is left out), and its rewards in their order."""

    sections = ()
    place = Place("The Caverns", "Monuments")
    source = "derived"

    monuments: MonumentRepo
    waves: MonumentRewardWaveFacts
    stats: StatBonusRepo

    def build(self) -> None:
        stacking, own = _stacking(self.stats.as_list)
        for one in made(self.monuments.as_list):
            unlocks = [MonumentUnlockLine(hours=unlock.hours_required, bonus=shipped(unlock.description))
                       for unlock in one.unlocks
                       if unlock.hours_required is not None]
            rewards = [self._reward(reward, stacking, own) for reward in one.rewards]
            self.add(str(one.name), MadeMonument(monument=one.index, name=one.name, unlocks=unlocks, rewards=rewards))

    def _reward(self, reward: MonumentReward, stacking: dict[str, list[RewardStacking]],
                own: dict[int, list[str]]) -> MonumentRewardLine:
        key = f"{reward.monument}:{reward.position}"
        wave = self.waves.get(key)
        curve = reward.bonus_curve
        return MonumentRewardLine(
            bonus=shipped(reward.description), decays=reward.value >= MonumentReward.DECAYS_FROM, value=reward.value,
            curve=curve if curve is not None and curve.kind != "constant" else None, wave=wave.wave if wave is not None else None,
            stacking=stacking.get(key, []), multiplies_rewards=own.get(int(reward.position), []))


def _stacking(stats: list[StatBonus]) -> tuple[dict[str, list[RewardStacking]], dict[int, list[str]]]:
    """How each reward stacks in the stats that read it, by ``<monument>:<reward>``, each kind and stat
    once in order; and by reward position, the kinds the monument's own rule reads that reward as."""
    found: dict[str, list[RewardStacking]] = {}
    own: dict[int, list[str]] = {}
    for stat in stats:
        for grant in stat.grants:
            if grant.repository == MonumentRewardRepo.__name__:
                held = found.setdefault(grant.key, [])
                held += [made_kind for kind in grant.stacks
                         if (made_kind := RewardStacking(kind=kind, stat=stat.name)) not in held]
        if stat.id == MONUMENT_RULE:
            for term in stat.unresolved:
                matched = SELF_READ.match(term.term)
                if matched:
                    kinds = own.setdefault(int(matched.group(1)), [])
                    kinds += [kind for kind in term.stacks if kind not in kinds]
    return found, own
