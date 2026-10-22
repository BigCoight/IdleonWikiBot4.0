"""``Module:Divinity/data.json``: Divinity's offering costs, meditation styles and gods.

- **Styles** (`DivinityStyleRepo`): each style's picture, the Divinity level it
  opens at (``StyleLvReq``) and the game's text.
- **Offerings** (`DivinityOfferingCostRepo`): per divines pleased, each
  offering's cost, one column per offering headed by its odds, from the game's
  ``OfferingCost``.
- **Links** and **Blessings** (`DivinityGodRepo`): each god in the game's order:
  what linking to it grants (the major bonus, and the passive with its curve by
  Divinity level and the most it approaches), and its blessing: the game's
  text, its curve by blessing level, its most level, and its price in the
  currency it is paid in: the next level's at ``L`` (``costFormula``) and
  every level's to the most. The most is the base and every source that
  raises it at its most (``max_levels``, :mod:`core.wiki.max_levels`); a
  source with no top leaves the most, and the total, empty. A blessing the game
  scales by the character's own efficiency is drawn at the factor's low bound,
  with a generated note (``blessingNote``, :func:`core.bonuses.text_effect.scaled`).

"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.bonuses.text_effect import scaled
from idleonwikibot.core.wiki.cost_formula import geometric
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.common.level_curve import LevelCurve
from idleonwikibot.models.world5.divinity_god import DivinityGod
from idleonwikibot.repos.world5.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world5.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world5.divinity_style_repo import DivinityStyleRepo

#: The rule that raises every blessing's max level past its base.
BLESSING_MAX = "Divinity.BlessingMaxLV"

#: The wiki's file for a god's name where it spells the god as the game does not.
GOD_FILES = {"Kattlekruk": "Kattlecruk"}

#: How a blessing's price is written in each currency, where not as an amount.
COST_FORMATS = {"Bits": "bits", "Coins": "coins"}

#: What follows a blessing's price in a currency written as an amount.
COST_UNITS = {"Treasure": " Treasure", "Atoms": " Atoms"}


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    return str(text or "").replace("_", " ")


class Divinity(Subject):
    """Divinity's styles, offerings, links and blessings, and each god's links and blessing together (divines)."""

    styles = Table(
        DivinityStyleRepo,
        key="name",
        fields=("level_required", "description"),
        files={"style_file": "Divinity Style {name}.png"},
    )
    offerings = Table(
        DivinityOfferingCostRepo,
        key="divines_pleased",
        fields=("costs",),
        values={"c_heads": lambda rows: [(lambda odds: f"{odds * 100:g}%")(one) for one in (rows[0].odds if rows else [])]},
    )
    links = Table(
        "gods",
        key="name",
        fields=("granted_major", "granted_passive", "passive_curve", "granted_passive_max"),
        files={"name_file": "Divine Name- {god_file}.png"},
    )
    divines = Table(
        "gods",
        key="name",
        fields=("granted_major", "granted_passive", "passive_curve", "granted_passive_max",
                "blessing_max_level", "blessing_bonus", "blessing_curve", "blessing_note", "cost_formula", "cost_format",
                "cost_unit", "total_cost", "blessing_currency"),
        files={"name_file": "Divine Name- {god_file}.png"},
    )
    blessings = Table(
        "gods",
        key="name",
        fields=("blessing_max_level", "blessing_bonus", "blessing_curve", "blessing_note", "cost_formula", "cost_format",
                "cost_unit", "total_cost", "blessing_currency"),
        files={"name_file": "Divine Name- {god_file}.png"},
    )

    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def gods(self) -> list[DivinityGod]:
        """Every god, in the game's order."""
        return [one for one in self.source.repo(DivinityGodRepo).as_list if isinstance(one, DivinityGod)]

    def god_file(self, one: DivinityGod) -> str:
        return GOD_FILES.get(said(one.name), said(one.name))

    def blessing_curve(self, one: DivinityGod) -> LevelCurve | None:
        """The blessing a level as the code applies it: a scaled one at its factor's low bound."""
        if one.blessing_scale_low is None:
            return one.blessing_curve
        return LevelCurve.per_level(float(one.blessing_per_level) * float(one.blessing_scale_low))

    @functools.cached_property
    def _blessing_notes(self) -> dict[str, str]:
        return {found.key: mismatch_note(found) for found in scaled(self.gods())}

    def blessing_note(self, one: DivinityGod) -> str | None:
        """What the game's text and table do not say about the blessing; None where they say it all."""
        return self._blessing_notes.get(str(one.name))

    def cost_formula(self, one: DivinityGod) -> str:
        """The next blessing level's price at level ``L``: ``baseCost × increment^L``."""
        return geometric(float(one.blessing_base_cost), float(one.blessing_increment))

    @functools.cached_property
    def _blessing_max(self) -> dict[str, Any]:
        return max_level(self.source, BLESSING_MAX)

    def blessing_max_level(self, one: DivinityGod) -> int | None:
        """The blessing's most level with every source at its most; None where a source has no top."""
        most = self._blessing_max["most"]
        return None if most is None else int(most)

    def total_cost(self, one: DivinityGod) -> float | None:
        """Every blessing level's price, from none to the most; None where the most has no top."""
        most = self.blessing_max_level(one)
        return None if most is None else sum(one.blessing_cost_at(level) for level in range(most))

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises the blessings' max level past its base (:mod:`core.wiki.max_levels`)."""
        return {"blessing": self._blessing_max}

    def cost_format(self, one: DivinityGod) -> str:
        return COST_FORMATS.get(one.blessing_currency or "", "game")

    def cost_unit(self, one: DivinityGod) -> str | None:
        return COST_UNITS.get(one.blessing_currency or "")
