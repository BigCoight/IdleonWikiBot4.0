"""Spelunking's upgrade shop: what each upgrade gives and costs."""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.readouts import says
from idleonwikibot.core.wiki.rule_formula import CostRead, RuleCost
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.facts.world_7.spelunking.spelunking_shop.spelunking_cost_rule import (
    SPELUNKING_COST,
)
from idleonwikibot.overrides.constants import pending, section_column
from idleonwikibot.repos.plumbing.text.text_mark_readout_repo import TextMarkReadoutRepo
from idleonwikibot.repos.world_7.spelunking.spelunking_shop.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)

#: Which column of ``SpelunkUpg`` holds an upgrade's sentence. Named, because
#: `readouts.toml` addresses a reading by column and the two have to agree.
SHOP_TEXT = section_column(12)


def _filled(description: str, readouts: TextMarkReadoutRepo, section: str, row: int) -> str:
    """The same sentence, with the numbers a page can carry put in.

    Published **beside** the game's sentence rather than instead of it: a page
    that wants the words the game wrote, marks and all, still has them.

    The marks are addressed before the sentence is cut up, so an entry naming
    the second ``$`` of the game's own column goes on meaning that one after a
    clause between the two has been dropped. A mark with no entry -- because
    nobody has read that section, or because the number comes out of a save --
    comes back as `marks.UNSAYABLE`.

    ``{`` and ``@`` are left in. How a page writes a per-level bonus and a line
    break is the page's business, and the wiki's shapes are ``'''(N/Lvl)'''``
    and nothing at all.
    """
    return marks.resolve(
        says(marks.address(description))[0],
        readouts.says(section, SHOP_TEXT, str(row)),
    )


#: ``ShopUpgCost``, read with an upgrade's level as ``L``. A level of ``-1`` is
#: an upgrade nobody has unlocked: the rule's price there is the unlock's.
COST = CostRead(SPELUNKING_COST, "ShopUpgCost", "Spelunk[5][t]")

#: The level the game holds for an upgrade nobody has unlocked.
LOCKED = pending(-1)

#: What ``ShopUpgCost`` reads besides the upgrade, at none: a talent, a meal, the
#: character's spelunking level, and the Sushi and Jelly bonuses.
NO_DISCOUNTS: dict[str, object] = {
    "getbonus2(1,235,-1)": 0,
    "DNSM.h.CalcTalentMAP.h[235]": 0,
    "DNSM.h.MealBonusesS.h.SplkUpg": 0,
    "GetPlayersUsernames": [""],
    "PlayerDATABASE": {"h": {"": {"h": {"Lv0": {19: 0}}}}},
    'SushiStuff("RoG_BonusQTY",6,0)': 0,
    'SushiStuff("RoG_BonusQTY",27,0)': 0,
    'JellyOperation("RoG_BonusQTY",22,0)': 0,
}


def shop_cost(source: Source, upgrade: Any, at: int) -> RuleCost:
    """What upgrade ``at`` costs by level, before discounts, from the game's ``ShopUpgCost``."""
    row = {1: float(upgrade.cost_base), 2: float(upgrade.cost_increment), 7: int(upgrade.column), 8: int(upgrade.tier)}
    return COST.price(source, [at, 0], {**NO_DISCOUNTS, "CustomLists": {"h": {"SpelunkUpg": {at: row}}}})


def _rounded_up(value: float) -> str:
    """A price in whole amber, rounded up as the shop charges it."""
    return str(math.ceil(value))


def spelunking_upgrade_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade the spelunking shop sells, in the shop's own order.

    ``column`` is which of the shop's twenty-two columns it sits in, counted
    from 1 as the page counts them. ``order`` is its place across the whole
    shop, which is what the wiki numbers its pictures by.

    ``unlockCost`` and ``levelCost`` are what it costs to open the upgrade and
    what its first level costs, rounded up; ``costFormula`` is a level's cost
    at level ``L``. All three are the game's ``ShopUpgCost`` (:func:`shop_cost`):
    the unlock is its price at the locked level, ``-1``. They are the price with
    no player behind it -- a talent, a meal and a Sushi bonus all discount it,
    and none of them is a fact about the upgrade. ``costBase`` stays beside them
    because it is what the game's own row holds.

    ``description`` keeps the game's own marks. ``{`` is where the per-level
    bonus goes, ``@`` separates lines, and ``$`` and ``#`` are numbers the
    running game fills in. Putting any of them in is presentation -- a page that
    wants the sentence whole and a page that wants the parts both get what they
    need.

    ``filled`` is the same sentence with the numbers a page **can** carry put
    in, from `overrides/tables/readouts.toml`. It is beside the raw sentence and
    not instead of it, and the marks it cannot fill are marked rather than
    guessed. Six of the shop's rows have a number no page will ever have -- the
    stamina regen rate, the Exalted and Prisma drop chances, and the rest --
    and those say so.

    ``unlockedBy`` is **which upgrade has to be owned first**, by the same
    number the page puts on the pictures. The game holds it as a position in its
    own table, counted from 0, and ``ShopUpgVisible`` looks the save up at that
    position -- so it is one upgrade, not a count of them. The first upgrade is
    visible unconditionally and gets nothing.

    ``totalBonus`` is split off rather than dropped. It is the game's own live
    readout -- *"Total Bonus:+$ POW"* -- which says nothing without a save
    behind it, and the wiki has never printed one. Splitting it keeps every word
    the game wrote while letting a page show only the part that is a fact about
    the upgrade.
    """
    readouts = source.repo(TextMarkReadoutRepo)
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(SpelunkingUpgradeRepo).as_list):
        cost = shop_cost(source, one, at)
        said, total = says(str(one.description))
        rows.append(
            {
                "name": str(one.name),
                "nameKey": name_key(str(one.name)),
                "order": at + 1,
                "column": int(one.column) + 1,
                "tier": int(one.tier) + 1,
                "unlockCost": _rounded_up(cost.at(LOCKED)),
                "levelCost": _rounded_up(cost.at(0)),
                "costFormula": cost.formula,
                "description": said,
                "filled": _filled(str(one.description), readouts, "SpelunkUpg", at),
                "totalBonus": total,
                "bonusPerLevel": whole(one.bonus_per_level),
                "costBase": whole(one.cost_base),
                "costIncrement": whole(one.cost_increment),
                "maxLevel": whole(one.max_level),
                "unlockedBy": "" if at == 0 else int(one.unlocked_by) + 1,
            }
        )
    return rows
