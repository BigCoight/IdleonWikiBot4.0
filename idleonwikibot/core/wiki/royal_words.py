"""How the Royal Guardian's page words its statues, Glorification's price and the Statue Flairs."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.wiki.cost_formula import one_over
from idleonwikibot.core.wiki.curves import PerLevel, curve
from idleonwikibot.core.wiki.numbers import to_places
from idleonwikibot.core.wiki.rule_pricing import written
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.units import Percent
from idleonwikibot.overrides.constants import bot_parameter

#: The places a statue's multiplier is written to: the float's own noise past them.
CURVE_PLACES = bot_parameter(10, why="the places a statue's multiplier is written to: past them is the float's noise")


def statue_name(name: str | None, index: int) -> str:
    """The name the statue screen draws, else ``Royal Statue <n>`` (from 1)."""
    return name or f"Royal Statue {index + 1}"


def statue_curve(base: float, per: float) -> PerLevel:
    """A statue's ``}``, ``1 + (base + per · (level − 1)) / 100``, as a curve in the level."""
    return curve("add", per=to_places(Percent.to_fraction(per), CURVE_PLACES),
                 base=to_places(Percent.to_factor(base - per), CURVE_PLACES))


def enchant_line(rule: str, index: int) -> str:
    """An enchant's chance as the game writes it, with the statue's ``n``."""
    return f"{rule}, n = {index}"


def enchant_tries(odds: RulePrice | None, source: Source) -> str | None:
    """How many tries an enchant takes at level ``L``, one over its chance, as a calculator formula; None on a
    build without the rule."""
    return None if odds is None else one_over(written(odds, source))


def glory_price_note(shown: float | None, price: float | None) -> str | None:
    """What Glorification's shop shows before the first purchase, and what every purchase takes."""
    if shown is None or price is None:
        return None
    return f"The shop shows {shown:,.0f} before the first; every purchase takes {price:,.0f}."


def tier_heads(multis: Sequence[float]) -> list[str]:
    """Each flair tier's heading: ``Tier 1 (7x)``."""
    return [f"Tier {tier} ({multi:g}x)" for tier, multi in enumerate(multis, 1)]


def flair_intro(unlocked_by: str) -> str:
    """The flairs' introduction: the Armory upgrade that unlocks them, and what a tier does."""
    return (f"Unlocked by the Royal Armory's '''{unlocked_by}''' upgrade. Each tier is bought with the statue's "
            "marble, and multiplies the statue EXP of each statue of its kind deposited by the figure in its heading.")
