"""Run a test that reads a new rules fact against the 1.22 bundle, before the facts pass has.

A rules fact added on this branch is in no extracted facts section until
`extract --facts-only` runs on the main checkout. This reads the facts the
branch declares straight from the archived 1.22 bundle and hands them to the
named tests in place of `game_rules`. Reads only.

    python .claude/scratch/W28/check_cost_rules.py
"""

from __future__ import annotations

import gzip
from pathlib import Path

from idleonwikibot.core.extract import table_rules
from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.repos import code_rules
from idleonwikibot.repos.version import Version

BUNDLE = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz")
SECTIONS = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
#: The rules facts this branch adds, which no extracted facts section holds yet.
FACTS = (table_rules.SUMMONING_COSTS, table_rules.BUBBA_COST, table_rules.ATOM_COST, table_rules.ARMORY_COST, table_rules.SPELUNKING_COST, table_rules.CLAMWORKS_COST, table_rules.DUNGEON_ITEM_COST, table_rules.SNEAKING_COST, table_rules.BREEDING_COST, table_rules.MINIGAME_COSTS, table_rules.PALETTE_LEVEL_UP, table_rules.GEM_COST, table_rules.TOME_POINTS, table_rules.CORAL_COSTS, table_rules.MEASUREMENT_COST, table_rules.CAVERNS_SHOP_COSTS, table_rules.MARKET_COST, table_rules.COMPASS_COST, table_rules.SUSHI_COST, table_rules.JELLY_COST, table_rules.MINEHEAD_COST,
         table_rules.ARCANE_COST)


def cases(test: str) -> list[tuple[object, ...]]:
    """A parametrized test's cases, as its decorator lists them."""
    import tests.test_cost_formula as module

    mark = next(one for one in getattr(module, test).pytestmark if one.name == "parametrize")
    return [tuple(one) for one in mark.args[1]]


def main() -> None:
    data = gzip.decompress(BUNDLE.read_bytes())
    records, refused = read_facts(parse(data), data, FACTS)
    if refused:
        raise SystemExit(f"refused: {refused}")

    extracted = code_rules.game_rules
    def rules(repo: object, fact: str) -> dict[str, code_rules.GameRule] | None:
        record = records.get(fact)
        if record is None:
            return extracted(repo, fact)  # a fact main has already extracted
        return {key: code_rules.GameRule(name=f"{record['block']}.{key}", inputs=tuple(one.get("inputs", ())),
                                         statements=tuple(one.get("statements", ())), expression=one["expression"])
                for key, one in record["rules"].items()}

    import tests.test_cost_formula as module
    module.game_rules = rules  # type: ignore[assignment]
    version = Version("1.22", sections_root=SECTIONS)
    MASTERCLASS = cases("test_every_masterclass_cost_formula_is_the_games_rule")
    module.test_every_vault_cost_formula_is_the_games_rule(version)
    print("passed vault")
    for name in ("test_every_summoning_orion_and_poppy_cost_formula_is_the_games_rule",
                 "test_every_bubba_cost_formula_is_the_games_rule",
                 "test_every_atom_cost_formula_is_the_games_rule",
                 "test_every_armory_cost_formula_is_the_games_rule",
                 "test_every_spelunking_cost_formula_is_the_games_rule",
                 "test_every_clamworks_cost_formula_is_the_games_rule",
                 "test_every_dungeon_item_cost_formula_is_the_games_rule",
                 "test_every_sneaking_cost_formula_is_the_games_rule",
                 "test_every_breeding_cost_formula_is_the_games_rule",
                 "test_every_minigame_cost_formula_is_the_games_rule",
                 "test_every_palette_level_up_formula_is_the_games_rule",
                 "test_every_gem_shop_cost_formula_is_the_games_rule",
                 "test_every_tome_points_formula_is_the_games_rule",
                 "test_every_coral_cost_formula_is_the_games_rule",
                 "test_every_caverns_cost_formula_is_the_games_rule",
                 "test_every_market_cost_formula_is_the_games_rule",
                 "test_every_compass_cost_formula_is_the_games_rule",
                 "test_every_station_cost_formula_is_the_games_rule"):
        getattr(module, name)(version)
        print("passed", name)
    for case in MASTERCLASS:
        module.test_every_masterclass_cost_formula_is_the_games_rule(version, *case)
        print("passed", case[0])


if __name__ == "__main__":
    main()
