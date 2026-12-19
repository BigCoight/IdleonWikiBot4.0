"""Gaming's levelled upgrades, each as formulas of its level, from ``GamingStatType``."""

from __future__ import annotations

import ast
import math
from collections.abc import Callable, Mapping
from typing import Any

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import RuleBranch
from idleonwikibot.facts.world_5.gaming.gaming_bits_rules import GAMING_BITS_RULES
from idleonwikibot.facts.world_5.gaming.gaming_bits_texts import GAMING_BITS_TEXTS
from idleonwikibot.facts.world_5.gaming.gaming_shop_rules import (
    GAMING_SHOP_RULES,
    GAMING_SHOP_TEXTS,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve, fit_level_curve
from idleonwikibot.models.world_5.gaming.gaming_bits_texts import GamingBitsTexts
from idleonwikibot.models.world_5.gaming.gaming_shop_upgrade import GamingShopUpgrade
from idleonwikibot.overrides.constants import bot_parameter, pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_factors import factor_reading, slot_term
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.world_5.gaming.gaming_import_repo import GamingImportRepo

#: Where each shop keeps an upgrade's level, by the upgrade's place. Read from
#: the branches: ``ImportItemBonus`` reads ``GamingSprout[25 + t][0]``,
#: ``AcornShopBonus`` ``GamingSprout[27][2]``, ``[27][3]`` and
#: ``OptionsListAccount[415]``, ``RatShopBonuses`` ``GamingSprout[33][t + 1]``,
#: the Mutate upgrade ``Gaming[7]``, the Bog Log ``OptionsListAccount[497]``.
ACORN_LEVELS = ("GamingSprout[27][2]", "GamingSprout[27][3]", "OptionsListAccount[415]")
MUTATE_LEVEL = "Gaming[7]"
LOG_ROUND = "OptionsListAccount[497]"
#: The snail's level, and its failed tries since its last level, which raise
#: the next try's chance; a "base" chance is at none.
SNAIL_LEVEL, SNAIL_TRIES = "GamingSprout[32][1]", "GamingSprout[32][2]"
#: What the snail's three numbers are, by ``SnailStuff``'s ``t``.
SNAIL = ("Success Chance", "Reset Chance If It Fails", "Bits Multiplier")

#: The three shop upgrades the Acorn Shop and King Rat each sell.
SHOP_SIZE = pending(3)

#: The import each shop belongs to, by its place among the imports.
ACORN_IMPORT = pending(2)
LOG_IMPORT = pending(5)
SNAIL_IMPORT = pending(7)
RAT_IMPORT = pending(8)

#: The save slots the bits rule reads, by their names in ``overrides/names/save_indexes/``, and the
#: stat's own rule, from which a factor reading one slot is taken.
BIGGEST_NUGGET, PALETTE_ON = "Biggest gold nugget", "Palette screen on"
POING_SCORE, CROWNS_FOUND = "POiNG high score", "King Rat crowns found"
BITS_RULE = "SproutValueNonPlantMulti"
#: What the game writes after a list's slot to read how many it holds.
COUNTED = ".length"

#: The branch whose inputs every shop branch of ``GamingStatType`` shares: the upgrade, then an
#: unused second argument, as each build names them.
INPUTS_OF = "ImportItemBonus"

#: What a formula may call, as a calculator evaluates it.
def _power(base: float, exponent: float) -> float:
    """``Math.pow``: NaN, not an error, for a negative base to a fraction; the
    calculator works both arms of a choice before it picks one."""
    try:
        return math.pow(base, exponent)
    except (ValueError, OverflowError):
        return math.nan if base < 0 else math.inf


_FUNCTIONS: dict[str, Callable[..., float]] = {
    "pow": _power, "max": max, "min": min, "floor": math.floor, "ceil": math.ceil,
    "jsround": lambda x: math.floor(x + 0.5),
    "ifless": lambda a, b, then, other: then if a < b else other,
    "ifequal": lambda a, b, then, other: then if a == b else other,
}
_ALLOWED = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Constant, ast.Load,
            ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod, ast.USub)


def value_at(formula: str, level: float) -> float:
    """``formula`` at ``level``, as a calculator works it.

    Raises:
        RuleRefused: If the formula holds anything but arithmetic of ``L``.
    """
    tree = ast.parse(formula, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED) or (isinstance(node, ast.Name) and node.id not in {"L", *_FUNCTIONS}):
            raise RuleRefused(f"`{formula}` holds {type(node).__name__}")
    return float(eval(compile(tree, "<formula>", "eval"), {"__builtins__": {}}, {"L": level, **_FUNCTIONS}))


class GamingShopUpgradeRepo(Repository[GamingShopUpgrade]):
    """``_customblocks.gaming_shop_rules`` run for each upgrade, keyed by name.

    An import's price reads its box's two cost columns, taken from
    :class:`GamingImportRepo`; every other term a formula reads is the upgrade's
    own level. A formula that reads anything else is refused and reported.
    """
    place = Place("Gaming")
    source = "derived"

    imports: GamingImportRepo
    #: The shop rules' inputs as this build names them.
    inputs: tuple[str, ...] = ()

    def build(self) -> None:
        rules = self.fact(GAMING_SHOP_RULES)
        texts = self.fact(GAMING_SHOP_TEXTS)
        if rules is None or texts is None:
            return
        code = {key: str(rule["expression"]) for key, rule in rules.model_dump()["rules"].items()}
        self.inputs = rules.rule(INPUTS_OF).inputs
        imports = list(self.imports.by_key.values())
        for one in imports:
            level = f"GamingSprout[{25 + one.index}][0]"
            boxes = {f"CustomLists.h.GamingBoxes[{one.index}][1]": float(one.cost_mantissa),
                     f"CustomLists.h.GamingBoxes[{one.index}][2]": float(one.cost_exponent)}
            self._add("import", one.index, str(one.name), str(one.bonus),
                      code["ImportItemBonus"], code["ImportItemCOST"], {level: "L", **boxes})
        named = {one.index: str(one.name) for one in imports}
        for index in range(SHOP_SIZE):
            self._add("acorn", index, f"{named.get(ACORN_IMPORT, '')} (Upgrade {index + 1})",
                      _words(texts.acorn[index]) if index < len(texts.acorn) else "",
                      code["AcornShopBonus"], code["AcornShopCost"], {ACORN_LEVELS[index]: "L"})
            self._add("rat", index, f"{named.get(RAT_IMPORT, '')} (Upgrade {index + 1})",
                      _words(texts.rat[index]) if index < len(texts.rat) else "",
                      code["RatShopBonuses"], code["RatShopCost"], {f"GamingSprout[33][{index + 1}]": "L"})
        drawn = self.fact(GAMING_BITS_TEXTS) or GamingBitsTexts.none()
        self._add("mutate", 0, "Mutation (Upgrade)", drawn.mutation, code["SproutGrowthCHANCEperMUT"],
                  code["MutateUpgCosts"], {MUTATE_LEVEL: "L"}, shown=drawn.mutation_scale)
        self._add("log", 0, f"{named.get(LOG_IMPORT, "")} (Highest Round)", drawn.log, code["LogGameMulti"],
                  "", {LOG_ROUND: "L"})
        # The snail's numbers by its level, before Caverns upgrades and failed tries.
        for index, what in enumerate(SNAIL):
            self._add("snail", index, f"{named.get(SNAIL_IMPORT, '')} ({what})",
                      drawn.snail if what == SNAIL[-1] else "", code["SnailStuff"], "",
                      {SNAIL_LEVEL: "L", SNAIL_TRIES: 0}, others=0)
        bits = self.fact(GAMING_BITS_RULES)
        if bits is not None:
            self._bits_multipliers(bits.rules, drawn)
        # A Royale plant's chance to find a crown by its evolution ``L``, before bonuses.
        self._add("crown", 0, f"{named.get(RAT_IMPORT, '')} (Crown Chance)", "", code["RatCrownOdds"], "",
                  {self.inputs[0]: "L"}, others=0, inputs=())

    def _bits_multipliers(self, rules: Mapping[str, RuleBranch], drawn: GamingBitsTexts) -> None:
        """The bits multipliers the game reads from a save value: a factor of the bits rule, or a branch of its own."""
        code = {key: rule.expression for key, rule in rules.items()}
        try:
            nugget = factor_reading(code[BITS_RULE], slot_term(BIGGEST_NUGGET))
            palette = factor_reading(code[BITS_RULE], slot_term(PALETTE_ON))
        except RuleRefused as error:
            self.refused(f"{GAMING_BITS_RULES.name} {BITS_RULE}", error)
            return
        for shop, name, bonus, level, text in (
            ("nugget", "Biggest Gold Nugget", nugget, slot_term(BIGGEST_NUGGET), ""),
            ("palette", "Palette Screen On", palette, slot_term(PALETTE_ON), ""),
            ("poing", "POiNG High Score", code["GamingPOINGmulti"], slot_term(POING_SCORE), ""),
            ("crowns", "King Rat Crowns Found", code["RatBitMulti"], slot_term(CROWNS_FOUND) + COUNTED, drawn.crowns),
            ("logbook", "Log Book Species Discovered", code["LogBookBitBonus"], rules["LogBookBitBonus"].inputs[0], drawn.species),
        ):
            terms: dict[str, str | float] = {level: "L"}
            self._add(shop, 0, name, text, bonus, "", terms, others=0, inputs=())

    def _add(self, shop: str, index: int, name: str, text: str, bonus: str, cost: str,
             terms: Mapping[str, Any], others: float | None = None,
             inputs: tuple[str, ...] | None = None, shown: float = 1) -> None:
        inputs = self.inputs if inputs is None else inputs
        arguments = (index, 0)[:len(inputs)]
        try:
            bonus_formula = level_formula(bonus, terms, inputs, arguments, others)
            cost_formula = level_formula(cost, terms, inputs, arguments, others) if cost else ""
            # A value no shape draws is its formula, which the calculator works.
            # The curve is the value as the text draws it: a screen may draw the rule's value scaled.
            drawn = bonus_formula if shown == 1 else f"{shown} * ({bonus_formula})"
            curve = (_exact(fit_level_curve(lambda level: value_at(drawn, level)), drawn)
                     or LevelCurve(kind="formula", formula=drawn))
        except RuleRefused as error:
            self.refused(f"{GAMING_SHOP_RULES.name} {shop} {index}", error)
            return
        self.add(name, GamingShopUpgrade(shop=shop, index=index, name=name, text=text,
                                         bonus_formula=bonus_formula, cost_formula=cost_formula,
                                         bonus_curve=curve))


#: The levels a fitted curve is checked at, and how near it must come: a fit
#: works to a screen's rounding (a twentieth), which a bonus below one passes
#: with a line through any curve.
CHECKED_AT = bot_parameter((1, 2, 3, 10, 50, 100, 700), why="a bound, step or probe of the bot's own search, not a value of the game")
NEAR = bot_parameter(1e-6, why="a bound, step or probe of the bot's own search, not a value of the game")


def _exact(curve: LevelCurve | None, formula: str) -> LevelCurve | None:
    """``curve`` where it gives the formula's value at every checked level, else None."""
    if curve is None:
        return None
    for level in CHECKED_AT:
        want = value_at(formula, level)
        if abs(curve.at(level) - want) > NEAR * max(1.0, abs(want)):
            return None
    return curve


def _words(drawn: str) -> str:
    """The screen's words as text: ``_`` is a space, and ``,`` a line break it draws."""
    return " ".join(drawn.replace("_", " ").replace(",", " ").split())
