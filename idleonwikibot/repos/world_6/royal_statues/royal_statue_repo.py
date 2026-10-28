"""A Royal Statue of the Armory: what it boosts, how its bonus grows, and what it takes."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts._core.rules import GameRule, RuleRefused
from idleonwikibot.facts.world_6.royal_guardian_rules import ROYAL_GUARDIAN_RULES
from idleonwikibot.facts.world_6.royal_statues.royal_statues import ROYAL_STATUES
from idleonwikibot.models.world_6.royal_statues.royal_statue import RoyalStatue
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import load, section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import readable

#: The entries of `Research` read in step.
DESCRIPTION, BASE_BONUS, BONUS_PER_LEVEL = section_indexes(
    "Research",
    "RoyalStatueDescription",
    "RoyalStatueBaseBonus",
    "RoyalStatueBonusPerLevel",
)


#: Where the statues' levels are kept, as the rules read it.
LEVELS = "RoyalG"


class RoyalStatueRepo(Repository[RoyalStatue]):
    """`Research[40..42]`, keyed by the statue's position.

    `RoyalG("StatueBon", t)` is `Research[41][t] + Research[42][t] * (level - 1)`
    (times the Armory's own boost), and the screen fills the `{` and `}` of
    `Research[40][t]` with it. The game's placeholder statues, whose text is a
    bare number, are its own rows and are kept, marked :attr:`placeholder`.

    The odds are `RoyalG("StatueUpgOdds", t)` run at level 0 (a restore) and
    level 1 (an enchant). A statue's name is the picture the screen draws it as,
    read by a person into ``overrides/names/royal_statue_names.toml``; a glyph
    the file does not list is a problem, and one it lists as blank names no one.
    """

    sections = ("Research",)
    place = Place("Royal Statues")

    def build(self) -> None:
        found = in_step(self, "Research", DESCRIPTION, BASE_BONUS, BONUS_PER_LEVEL)
        rules = self.rules(ROYAL_GUARDIAN_RULES)
        screen = self.fact(ROYAL_STATUES)
        if found is None or rules is None or screen is None:
            return
        names = {
            str(one["glyph"]): str(one["name"])
            for one in load("royal_statue_names").get("statue", [])
        }
        glyphs = [str(one) for one in screen.glyphs]
        try:
            per_try = int(rules["Statue_Cost"].run(0, 0))
            rule = readable(
                _enchant_arm(rules["StatueUpgOdds"].expression),
                {"t": "n", f"{LEVELS}[0][t]": "L"},
            )
        except RuleRefused as error:
            self.refused("its rule", error)
            return
        for index, (description, base_bonus, bonus_per_level) in enumerate(
            zip(*found, strict=True)
        ):
            glyph = glyphs[index] if index < len(glyphs) else None
            if glyph is not None and glyph.strip() and glyph not in names:
                self.version.problem(
                    f"{type(self).__name__}: statue {index}'s name picture {glyph!r} is not read"
                )
            try:
                row = RoyalStatue(
                    index=index,
                    description=description,
                    base_bonus=base_bonus,
                    bonus_per_level=bonus_per_level,
                    placeholder=str(description).strip().isdigit(),
                    name=(names.get(glyph) or None) if glyph else None,
                    restore_item=f"{screen.restore_prefix}{index}",
                    restore_chance=_odds(rules["StatueUpgOdds"], index, 0),
                    enchant_item=str(screen.enchant_item),
                    enchant_chance=_odds(rules["StatueUpgOdds"], index, 1),
                    enchant_rule=rule,
                    items_per_try=per_try,
                )
            except (RuleRefused, ValueError) as error:
                self.refused(f"Research[{DESCRIPTION}][{index}]", error)
                continue
            self.add(str(index), row)


def _enchant_arm(expression: str) -> str:
    """The odds rule's arm for a statue already restored: ``level == 0 ? restore : enchant``.

    Raises:
        RuleRefused: If the rule is not a test of the level with two arms.
    """
    tree = parse(f"({expression});".encode())
    node = tree.root_node.named_children[0].named_children[0]
    while node.type == "parenthesized_expression" and node.named_children:
        node = node.named_children[0]
    arm = (
        node.child_by_field_name("alternative")
        if node.type == "ternary_expression"
        else None
    )
    if arm is None or arm.text is None:
        raise RuleRefused("the statue odds are not a restore arm and an enchant arm")
    return arm.text.decode("utf-8")


def _odds(rule: GameRule, statue: int, level: int) -> float:
    """The chance one try succeeds on ``statue`` at ``level``."""
    bindings: dict[str, Any] = {LEVELS: {0: {statue: level}}}
    return rule.run(statue, 0, bindings=bindings)
