"""An enemy's fighting numbers: its stats, a boss's facts and its weakness."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.overrides import bosses, difficulties
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.enemy_rules import EnemyRules as EnemyRulesRepository
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.world_6.compass.compass_rules import CompassRules
from idleonwikibot.repos.world_6.compass.windwalker_rules_facts import (
    WindwalkerRulesFacts,
)


def enemy_stats(
    attack: float | None, health: float, defence: float | None, exp: float | None, source: Source
) -> dict[str, Any]:
    tempest = source.repo(EnemyRulesRepository).only(TempestDropsFacts)
    rules = source.repo(EnemyRulesRepository).only(EnemyRulesFacts)
    return {
        "attack": attack,
        "health": health,
        "defence": defence,
        "exp": exp,
        "accuracy": (
            [defence / float(tempest.accuracy_low_divide), defence * float(tempest.accuracy_high_times)]
            if tempest is not None and defence is not None else None
        ),
        "defence0": (
            rules.damage.defence_for_no_damage(attack) if rules is not None and attack is not None else None
        ),
    }


#: Why a boss monster's row differs from ``MonsterDefinitions``.
BossFacts = dict[str, Any]


def boss_facts(source: Source) -> tuple[dict[str, BossFacts], set[str]]:
    """Each fought boss monster's stats at the fight and the items its kill adds once,
    and the boss monsters no fight uses.

    Empty where the build predates the boss rules.
    """
    rules = source.repo(BossRulesFacts).row()
    if rules is None:
        return {}, set()
    details = source.repo(BossDetailRepo)
    letters = difficulties()
    found: dict[str, BossFacts] = {}
    unfought: set[str] = set()
    for fight in rules.fights:
        if fight.boss >= len(bosses()):
            continue
        prefix = bosses()[fight.boss]
        unfought |= {f"{prefix}{letter}" for letter in letters[fight.difficulties:]}
        for difficulty, letter in enumerate(letters[:fight.difficulties]):
            monster = f"{prefix}{letter}"
            row = details.get(monster)
            if row is None:
                continue
            showdowns = fight.health.kind == "showdowns"
            handled = rules.kill(monster) or next(
                ((one, 0) for one in rules.kills if one.monsters[0].startswith(prefix)), None)
            found[monster] = {
                "health": fight.health.at(float(row.health), difficulty),
                # The Emperor's fight reads Kattlekruk's slot for both: left out.
                "defence": None if showdowns else float(row.defence),
                "exp": None if showdowns else float(row.exp),
                "scaled": "showdowns" if showdowns else None,
                "once": {one.item for one in handled[0].splices} if handled else set(),
            }
    return found, unfought


def enemy_weakness(coins: float | None, source: Source) -> str | None:
    tempest = source.repo(EnemyRulesRepository).only(TempestDropsFacts)
    rules = source.repo(CompassRules).only(WindwalkerRulesFacts)
    if coins is None or tempest is None or rules is None or not rules.elements:
        return None
    return str(rules.elements[tempest.weakness(coins) % len(rules.elements)])
