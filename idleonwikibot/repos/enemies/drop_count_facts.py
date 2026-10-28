"""The average count of a monster's drop per kill, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.enemies.coin_drop_rule import COIN_DROP
from idleonwikibot.models.enemies.drop_count import DropCount
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_real
from idleonwikibot.repos._core.places import Place

RULE = "DropOdds"

#: The drop's chances the table holds: the coin chance of most monsters, and
#: of the rest but a few (``MonsterDrops``' ``COIN`` rows).
CHANCES = bot_parameter((0.5, 1.0), why="a bound, step or probe of the bot's own search, not a value of the game")

#: The drop rates the table holds. Up to 5 the counts are irregular, and each
#: rate either column changes at is here: just above 2 a 100% drop gives two,
#: at 2.5 three; just above 4 a 50% drop gives two, at 5 three. Past that a
#: kill gives the chance times the rate, rounded, so the rows widen to 2
#: million.
DROP_RATES = bot_parameter((1.0, 1.5, 2.0, 2.01, 2.5, 3.0, 4.0, 4.01, 5.0, 7.0, 9.0, 11.0, 13.0, 15.0, 20.0, 50.0, 100.0,
              250.0, 500.0, 1e3, 2e3, 5e3, 1e4, 2.5e4, 5e4, 1e5, 2.5e5, 5e5, 1e6, 2e6), why="a bound, step or probe of the bot's own search, not a value of the game")

#: One kill, the rule's first input.
KILLS = bot_parameter(1, why="a bound, step or probe of the bot's own search, not a value of the game")

#: The draw is scanned at this many points for where its outcome changes, and
#: each change is then found to twelve places.
SCAN = bot_parameter(1000, why="a bound, step or probe of the bot's own search, not a value of the game")


class DropCountFacts(Repository[DropCount]):
    """One row per chance and drop rate, keyed ``chance:drop rate``.

    The rule draws ``c.randomFloat()`` into ``ItemDropFloat`` and compares it
    with thresholds of the chance and rate; the average is the outcome of each
    stretch of the draw times the stretch's length, the stretches found on the
    rule itself.
    """
    place = Place("Enemies")

    def build(self) -> None:
        rules = self.rules(COIN_DROP)
        if rules is None:
            return
        for chance in CHANCES:
            for rate in DROP_RATES:
                try:
                    expected = _average(rules[RULE], chance, rate)
                except RuleRefused as error:
                    self.refused(f"{COIN_DROP.name}", error)
                    return
                row = DropCount(chance=chance, drop_rate=rate, expected=expected)
                self.add(f"{chance:g}:{rate:g}", row)


def _count(rule: GameRule, chance: float, rate: float, draw: float) -> float:
    bindings: dict[str, Any] = {
        "random.randomFloat()": draw,
        "DummyNumbersStatManager": {"h": {}},
        "DNSM": {"h": {}},
        'TotalStats("Drop_Rarity")': rate,
    }
    return rule.run(KILLS, chance, bindings=bindings, with_statements=True)


def _average(rule: GameRule, chance: float, rate: float) -> float:
    """The count averaged over a uniform draw from ``[0, 1)``."""
    points = [one / SCAN for one in range(SCAN)] + [1.0 - 1e-12]
    counts = [_count(rule, chance, rate, one) for one in points]
    edges = [0.0]
    for low, high, before, after in zip(points, points[1:], counts, counts[1:], strict=False):
        if before != after:

            def changed(draw: float, before: float = before) -> bool:
                return _count(rule, chance, rate, draw) != before

            edge = least_real(changed, low, high, 12)
            edges.append(high if edge is None else edge)
    edges.append(1.0)
    total = 0.0
    for start, end in zip(edges, edges[1:], strict=False):
        total += (end - start) * _count(rule, chance, rate, (start + end) / 2)
    return round(total, 9)
