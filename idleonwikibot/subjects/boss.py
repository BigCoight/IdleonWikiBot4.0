"""``Module:Bosses/data.json``: the six boss fights, the world bosses' spawns, the Emperor's showdowns.

- **Bosses** (`BossDetailRepo`, `BossRulesFacts`): one entry per boss, one
  difficulty per monster the door offers. A difficulty's health, defence and
  EXP are the fight's: the row's, times Kattlekruk's multiplier, or the
  Emperor's first showdown. The Emperor's defence and EXP, which his fight
  takes from Kattlekruk's slot, and his keys, from a row no fight reads, are
  left out. Attacks carry the game's damage by position, and no names: the game
  ships none, and the wiki's are the editors' notes on ``Data:Boss Notes``. A
  boss whose scene loads another boss's list, or whose hits are a rule rather
  than a list, has a ``hit`` instead: the Troll's ends the round, Kattlekruk's
  are its minions', the Emperor's take a share of the player's health.
  ``rolls`` is how many times a kill rolls the drop list.
- **Labels**: the Chaotic and third difficulties are named as the game names
  their monsters (``Chaotic Amarok``, ``Radiant Amarok``); the first is the
  wiki's ``Normal``. Images are the wiki's files.
- **World bosses** (`BossRulesFacts`'s ``spawns``): the first day each number of
  spawns is reached, up to the cap.
- **Showdowns** (`BossRulesFacts`, `EmperorBonusRepo`): the Emperor's health and
  reward for each of the first two cycles of rewards, and for any showdown ``L``
  as formulas in the calculator gadget's language: ``healthFormula``, and
  ``rewardFormula``, the position in ``rewards`` (one cycle) of its reward.
  ``bonuses`` is each reward once: the game's text, its curve by times awarded
  (`EmperorBonus.bonus_curve`) and how many showdowns of a cycle award it.
"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.core.wiki.values import number
from idleonwikibot.facts.enemy.boss_rules import BOSS_RULES
from idleonwikibot.facts.enemy.enemy_rules import ENEMY_RULES
from idleonwikibot.facts.misc.tempest_drops import TEMPEST_DROPS
from idleonwikibot.models.enemy.boss_rules import BossFight, BossRules
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.enemy.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.misc.map_name_repo import MapNameRepo
from idleonwikibot.repos.overrides import (
    bosses,
    difficulties,
    maps_per_world,
    worlds,
)
from idleonwikibot.repos.published import published
from idleonwikibot.repos.world6.emperor_bonus_repo import EmperorBonusRepo
from idleonwikibot.subjects.shared import multiplier

#: The wiki's name for the first difficulty; the game names only the others.
FIRST = "Normal"

#: The wiki's image for each difficulty, by position.
IMAGES = ("{page} (boss).png", "{page} (Chaotic boss).png", "{page} (Nightmare boss).png")

#: How many showdowns the table lists: two cycles of rewards.
CYCLES = 2


def _labels(names: list[str]) -> list[str]:
    """Each difficulty's label: the wiki's first, then what the game's names add to the boss's."""
    if len(names) < 2:
        return [FIRST] * len(names)
    base = names[1].split(" ", 1)[1] if " " in names[1] else names[1]
    return [FIRST] + [name.removesuffix(base).strip() or name for name in names[1:]]


def _accuracy(source: Source, defence: float | None) -> list[float] | None:
    """The accuracy that hits 5% and 100% of the time, by the game's rule."""
    tempest = source.repo(published(TEMPEST_DROPS)).row()
    if tempest is None or defence is None:
        return None
    return [defence / float(tempest.accuracy_low_divide), defence * float(tempest.accuracy_high_times)]


def _defence0(source: Source, damage: float) -> float | None:
    rules = source.repo(published(ENEMY_RULES)).row()
    return rules.damage.defence_for_no_damage(damage) if rules is not None else None


def _hit(fight: BossFight, rules: BossRules, source: Source) -> dict[str, Any] | None:
    """How a boss that does not hit from its own list hits."""
    if fight.map == rules.round_ends_on_map:
        return {"kind": "round"}
    heal = rules.minion_heal
    if heal.boss == fight.boss:
        minion = source.repo(EnemyRepo).get(heal.monster)
        damage = (
            float(minion.details.damages[0])
            if minion is not None and minion.details is not None and minion.details.damages else None
        )
        return {"kind": "minions", "id": heal.monster, "name": source.enemy_name(heal.monster),
                "damage": damage, "defence0": _defence0(source, damage) if damage is not None else None,
                "seconds": float(heal.delay) / 1000, "heal": [float(one) for one in heal.percent]}
    if fight.health.kind == "showdowns":
        hit = rules.emperor_hit
        return {"kind": "share", "share": 1 / float(hit.max_hp_divisor), "cap": float(hit.cap),
                "heal": float(hit.heal)}
    return None


def _boss(fight: BossFight, rules: BossRules, source: Source) -> dict[str, Any] | None:
    prefix = bosses()[fight.boss]
    details = source.repo(BossDetailRepo)
    rows = [details.get(f"{prefix}{letter}") for letter in difficulties()[:fight.difficulties]]
    if any(row is None for row in rows):
        return None
    names = [source.enemy_name(str(row.internal_name)) for row in rows if row is not None]
    page = names[0]
    labels = _labels(names)
    showdowns = fight.health.kind == "showdowns"
    own_list = fight.damage_row == fight.boss
    kill = rules.kill(f"{prefix}{difficulties()[0]}") or next(
        ((one, 0) for one in rules.kills if one.monsters[0].startswith(prefix)), None)
    key = next((one.item for one in kill[0].splices if one.item.startswith("Key")), None) if kill else None
    cards = {str(card.monster): card for _, card in source.repo(CardRepo).items()}
    place = source.repo(MapNameRepo).as_list[fight.map] if fight.map is not None else None
    per_world = maps_per_world()
    out: list[dict[str, Any]] = []
    for difficulty, row in enumerate(rows):
        assert row is not None
        monster = str(row.internal_name)
        card = cards.get(monster)
        defence = None if showdowns else float(row.defence)
        out.append({
            "id": monster,
            "label": labels[difficulty],
            "name": names[difficulty],
            "image": IMAGES[difficulty].format(page=page),
            "health": fight.health.at(float(row.health), difficulty),
            "healthTimes": float(fight.health.times[difficulty]) if fight.health.kind == "row_times" else None,
            "defence": defence,
            "accuracy": _accuracy(source, defence),
            "exp": None if showdowns else float(row.exp),
            "keys": None if showdowns else float(row.keys),
            "attacks": [
                {"damage": float(attack.damage),
                 "defence0": _defence0(source, float(attack.damage))}
                for attack in row.attacks
            ] if own_list else [],
            "card": (
                {"item": f"Cards{card.id}", "name": source.card_name(f"Cards{card.id}"),
                 "effect": str(card.effect), "bonus": float(card.bonus),
                 "chance": _card_chance(source, monster, f"Cards{card.id}")}
                if card is not None else None
            ),
        })
    return {
        "boss": prefix,
        "page": page,
        "area": str(place.name) if place is not None else None,
        "world": worlds()[fight.map // per_world] if fight.map is not None and fight.map // per_world < len(worlds())
        else None,
        "keyItem": {"item": key, "name": source.item_name(key)} if key and not showdowns else None,
        "rolls": kill[0].rolls if kill else None,
        "hit": None if own_list else _hit(fight, rules, source),
        "difficulties": out,
    }


def _card_chance(source: Source, monster: str, card: str) -> float | None:
    """The card's chance in the list the monster's kill rolls."""
    table = source.repo(MonsterDropRepo).get(monster)
    found = next((one for one in table.drops if one.item == card), None) if table is not None else None
    return float(found.chance) if found is not None else None


def _reward(text: str, value: float) -> str:
    """A showdown reward as the game's screen writes it: ``$`` and ``{`` the value, ``}`` the multiplier."""
    return text.replace("$", "{").replace("{", number(value)).replace("}", multiplier(1 + value / 100))


def _showdowns(rules: BossRules, source: Source) -> dict[str, Any] | None:
    fight = next((one for one in rules.fights if one.health.kind == "showdowns"), None)
    rewards = source.repo(EmperorBonusRepo)
    at: dict[int, str] = {}
    for _, bonus in rewards.items():
        for position in bonus.awarded_at:
            at[int(position)] = _reward(str(bonus.bonus), float(bonus.value))
    if fight is None or not at:
        return None
    bonuses = [
        {"text": str(bonus.bonus).replace("_", " "), "perCycle": len(bonus.awarded_at),
         **({"curve": {**drawn, "counter": "award"}} if bonus.bonus_curve is not None
            and (drawn := fitted_curve(bonus.bonus_curve)) is not None else {})}
        for _, bonus in rewards.items() if bonus.awarded_at
    ]
    cycle = max(at) + 1
    base, ratio = float(fight.health.base or 0), float(fight.health.ratio or 1)
    return {
        "base": base,
        "ratio": ratio,
        "cycle": cycle,
        "healthFormula": cost_formula.check(
            f"{cost_formula.number(base)} * pow({cost_formula.number(ratio)}, L - 1)"
        ),
        "rewardFormula": cost_formula.check(f"(L - 1) % {cycle}"),
        "rewards": [at.get(won) for won in range(cycle)],
        "bonuses": bonuses,
        "rows": [
            {"showdown": won + 1, "health": fight.health.after(won), "reward": at.get(won % cycle)}
            for won in range(cycle * CYCLES)
        ],
    }


def _world_bosses(rules: BossRules, source: Source) -> list[dict[str, Any]]:
    return [
        {
            "id": spawn.monster,
            "name": source.enemy_name(spawn.monster),
            "cap": spawn.cap,
            "schedule": [{"spawns": count, "days": spawn.first_day(count)} for count in range(1, spawn.cap + 1)],
        }
        for spawn in rules.spawns
    ]


def _payload(source: Source, version: str) -> dict[str, Any]:
    """The boss fights, the world bosses' spawns and the Emperor's showdowns."""
    rules = source.repo(published(BOSS_RULES)).row()
    found = [_boss(fight, rules, source) for fight in rules.fights if fight.boss < len(bosses())] if rules else []
    listed = [one for one in found if one is not None]
    world_bosses = _world_bosses(rules, source) if rules else []
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "bosses": len(listed),
            "worldBosses": len(world_bosses),
        },
        "bosses": listed,
        "worldBosses": world_bosses,
        "showdowns": _showdowns(rules, source) if rules else None,
    }


class Bosses(Subject):
    """``Module:Bosses/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Bosses`` draws them itself."""

    bosses = Table("_bosses_rows", key="boss", notes=False)
    worldBosses = Table("_worldBosses_rows", key="name", notes=False)  # noqa: N815 - the module's name for the table
    values = Table("_no_rows", key="key", notes=False, values="_page_values")

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _bosses_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["bosses"])

    def _worldBosses_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["worldBosses"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("showdowns",)}

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
