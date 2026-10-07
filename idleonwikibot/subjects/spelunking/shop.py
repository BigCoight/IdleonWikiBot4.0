"""Spelunking's upgrade shop: what each upgrade gives and costs."""

from __future__ import annotations

import math
from fractions import Fraction
from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.core.wiki.cost_formula import check, number
from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.text_mark_readout_repo import TextMarkReadoutRepo
from idleonwikibot.repos.world7.spelunking.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)
from idleonwikibot.subjects.shared import name_key, says

#: Which column of ``SpelunkUpg`` holds an upgrade's sentence. Named, because
#: `readouts.toml` addresses a reading by column and the two have to agree.
SHOP_TEXT = 12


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


#: What ``ShopUpgCost`` multiplies a spelunking shop price by for where the
#: upgrade is drawn: 9.5 per column across, 6.3 per tier down. Held as exact
#: fractions -- the far corner of the shop is 9.5**21 * 6.3**3 * 1e16, and a
#: float carries about seventeen digits of that.
_SHOP_COLUMN_STEP = Fraction(19, 2)


_SHOP_TIER_STEP = Fraction(63, 10)


#: The two jumps the game makes partway along the shop, by the index it tests.
_SHOP_JUMPS = ((52, 10**7), (66, 10**9))


def _shop_cost(upgrade: Any, at: int) -> tuple[str, str]:
    """What an upgrade costs to unlock and what its first level costs.

    Both come out of the game's ``ShopUpgCost``, which is::

        (10 + level) * costBase * 9.5 ** column * 6.3 ** tier

    times a jump at the 52nd and 66th upgrade, and then quartered for a level
    that is already unlocked. So the first level costs ``2.5 * costBase * ...``
    and the unlock costs four times that.

    **The unlock figure follows the wiki's hand-written table, which may be a
    tenth too high.** Read literally, ``ShopUpgCost`` takes ``10 + level`` with
    a level of ``-1`` for an upgrade nobody has bought, which is nine rather
    than ten. The table a person typed uses ten -- four times the first level's
    price -- for all forty-three rows it covers, and that is what is published
    here, so the page does not change under the reader before the question is
    settled.

    Returned as strings. These are exact whole numbers of amber and the top of
    the shop is past 1e30, which no float holds.
    """
    cost = (
        Fraction(str(float(upgrade.cost_base)))
        * _SHOP_COLUMN_STEP ** int(upgrade.column)
        * _SHOP_TIER_STEP ** int(upgrade.tier)
    )
    for index, jump in _SHOP_JUMPS:
        if at >= index:
            cost *= jump
    return str(math.ceil(cost * 10)), str(math.ceil(cost * Fraction(5, 2)))


def cost_formula(upgrade: Any, at: int) -> str:
    """The cost of the next level at level ``L``, before discounts: ``ShopUpgCost`` for an
    unlocked upgrade, ``0.25 × (10 + L) × K × increment^L + L² + 5L``, where ``K`` is
    :func:`_shop_cost`'s ``costBase × 9.5^column × 6.3^tier`` with its jumps. A
    formula in the calculator gadget's language."""
    factor = float(upgrade.cost_base) * 9.5 ** int(upgrade.column) * 6.3 ** int(upgrade.tier)
    for index, jump in _SHOP_JUMPS:
        if at >= index:
            factor *= jump
    return check(f"0.25 * (10 + L) * {number(factor)} * pow({number(float(upgrade.cost_increment))}, L)"
                 " + L * L + 5 * L")


def spelunking_upgrade_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade the spelunking shop sells, in the shop's own order.

    ``column`` is which of the shop's twenty-two columns it sits in, counted
    from 1 as the page counts them. ``order`` is its place across the whole
    shop, which is what the wiki numbers its pictures by.

    ``unlockCost`` and ``levelCost`` are what it costs to open the upgrade and
    what its first level costs, from :func:`_shop_cost`; ``costFormula`` is a
    level's cost at level ``L`` (:func:`cost_formula`). They are the price with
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
        unlock_cost, level_cost = _shop_cost(one, at)
        said, total = says(str(one.description))
        rows.append(
            {
                "name": str(one.name),
                "nameKey": name_key(str(one.name)),
                "order": at + 1,
                "column": int(one.column) + 1,
                "tier": int(one.tier) + 1,
                "unlockCost": unlock_cost,
                "levelCost": level_cost,
                "costFormula": cost_formula(one, at),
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
