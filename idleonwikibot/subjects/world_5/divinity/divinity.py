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
- **Link sources** (`DivinityLinkSourceRepo`): each source that gives a god's link bonuses
  without the link: its gods, which of their major and minor bonuses the rules give from it, who
  has them and how it is had, with a generated note where a choice gives another god's bonus.
- **God Ranks** (`GodRankTermRepo`): every bonus a rule scales by God Rank, in
  the code's order. Each is named through the bonus flow (``StatFeeds``:
  its name, system, page and the game's text); one the flow names nowhere (a
  number in the rule) is Divinity's own. ``stat`` is the stat the rule
  computes, ``form`` ``times`` (so much per rank) or ``power`` (a factor per
  rank), ``past`` the ranks it starts after, ``perRank`` the amount where the
  code states it (a number, or an owned-or-not upgrade times its scale), and
  ``gods`` the gods a blessing rule reaches, with ``note`` generated where the
  game's text says every god and the code skips some.

"""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.bonuses.text_effect import scaled
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.wiki.cost_formula import at, check, folded, geometric
from idleonwikibot.core.wiki.effect_notes import mismatch_note
from idleonwikibot.core.wiki.max_levels import OWNED, max_level
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing, Subject, Table, Values, needs
from idleonwikibot.facts.world_5.divinity.divinity_blessing_rule import (
    DIVINITY_BLESSING_RULE,
)
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.world_5.divinity.divinity_god import DivinityGod
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_text import level_formula
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.world_5.divinity.divinity_god_repo import DivinityGodRepo
from idleonwikibot.repos.world_5.divinity.divinity_link_source_repo import (
    DivinityLinkSourceRepo,
)
from idleonwikibot.repos.world_5.divinity.divinity_offering_cost_repo import (
    DivinityOfferingCostRepo,
)
from idleonwikibot.repos.world_5.divinity.divinity_style_repo import DivinityStyleRepo
from idleonwikibot.repos.world_5.divinity.god_rank_term_repo import (
    GodRankTermRepo,
    flow_term,
    stat_of,
)
from idleonwikibot.repos.world_5.divinity.minor_link_repo import MinorLinkRepo
from idleonwikibot.repos.world_5.divinity.polytheism_repo import PolytheismRepo
from idleonwikibot.subjects._core.bonus_shown import FeedShown
from idleonwikibot.subjects.world_5.divinity.link_source import LinkSourceShown
from idleonwikibot.subjects.world_5.divinity.minor_link import MinorLinkCalculator
from idleonwikibot.subjects.world_5.divinity.polytheism import PolytheismCalculator
from idleonwikibot.views.plumbing.bonus_index import index as bonus_views

#: The rule that raises every blessing's max level past its base.
BLESSING_MAX = "Divinity.BlessingMaxLV"

#: The wiki's file for a god's name where it spells the god as the game does not.
GOD_FILES = {"Kattlekruk": "Kattlecruk"}

#: How a blessing's price is written in each currency, where not as an amount.
COST_FORMATS = {"Bits": "bits", "Coins": "coins"}

#: What follows a blessing's price in a currency written as an amount.
COST_UNITS = {"Treasure": " Treasure", "Atoms": " Atoms"}


#: The terms the scaled blessing's rule reads of the character, as the page fields the reader fills
#: (the fields :data:`core.wiki.cost_formula.PAGE_INPUTS` names) and the words their boxes carry.
BLESSING_FIELDS = {
    'SkillStats("AllEfficiencies")': ("allEfficiency", "All Skill Efficiency"),
    "DNSM.h.AlchBubbles.h.MinEff": ("miningEfficiency", "Mining Efficiency bubble"),
    "DNSM.h.AlchBubbles.h.ChopEff": ("choppingEfficiency", "Choppin Efficiency bubble"),
    'TotalStats("STR")': ("totalStr", "STR"),
    'TotalStats("AGI")': ("totalAgi", "AGI"),
    'TotalStats("WIS")': ("totalWis", "WIS"),
}

#: The rule a god's blessing is computed by: a God Rank term in it reaches the gods it does not skip.
BLESSING = "Divinity.BlesssBonus"


def _owned(term: str) -> bool:
    """Whether ``term`` (``Ninja('EmporiumBonus', 33, 0)``) is an owned-or-not call: 1 when owned."""
    block, _, rest = term.partition("(")
    return (block, rest.partition(",")[0].strip("'\" ")) in OWNED


def god_rank_rows(source: Source) -> list[dict[str, Any]]:
    """Every bonus the game scales by God Rank, as :mod:`subjects.divinity` describes."""
    stats = source.repo(StatBonusRepo).by_key
    gods = [spaced(one.name) for one in source.repo(DivinityGodRepo).as_list if isinstance(one, DivinityGod)]
    rows: list[dict[str, Any]] = []
    for term in source.repo(GodRankTermRepo).as_list:
        stat = stats.get(stat_of(term))
        feed = source.repo(bonus_views.StatFeeds).feed(stat_of(term), flow_term(term))
        named = FeedShown.of(feed.bonus, source, name=feed.name, item=feed.item).published(source.item_name) if feed is not None else None
        row: dict[str, Any] = {"order": len(rows) + 1, "stat": stat.name if stat is not None else None,
                               "form": term.form, "past": term.past}
        if named is not None:
            row.update({key: named.get(key) for key in ("name", "system", "page", "text", "picture")})
        number = term.by.replace(".", "", 1).isdigit()
        if number or _owned(flow_term(term)):
            row["perRank"] = (float(term.by) if number else 1) * float(term.scale)
        if stat_of(term) == BLESSING:
            row["gods"] = [god for at, god in enumerate(gods) if at not in term.unless]
            skipped = [god for at, god in enumerate(gods) if at in term.unless]
            if skipped and named is not None and "all" in str(named.get("text", "")).lower():
                row["note"] = (f"The game's text says all Divinity gods; its code applies this to every god's "
                               f"Blessing bonus except {', '.join(skipped)}'s, which has its own formula.")
        rows.append(row)
    return rows


class Divinity(Subject):
    """Divinity's styles, offerings, links and blessings, and each god's links and blessing together (divines)."""

    place = Place("Divinity")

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
        values="blessing_values",
    )
    blessings = Table(
        "gods",
        key="name",
        fields=("blessing_max_level", "blessing_bonus", "blessing_curve", "blessing_note", "cost_formula", "cost_format",
                "cost_unit", "total_cost", "blessing_currency"),
        files={"name_file": "Divine Name- {god_file}.png"},
        values="blessing_values",
    )

    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")
    godRanks = Table("_god_rank_rows", key="order", notes=False)  # noqa: N815 - the module's name for the table
    linkSources = Table(DivinityLinkSourceRepo, key="title", row=LinkSourceShown,  # noqa: N815 - the module's name for the table
                        hidden=("giver", "name", "pick", "gods", "at_once", "major", "minor", "minor_of_other",
                                "account", "needs_link", "gems"))
    minorLink = Values(MinorLinkRepo, row=MinorLinkCalculator)  # noqa: N815 - the module's name for the table
    polytheism = Values(PolytheismRepo, row=PolytheismCalculator)

    def gods(self) -> list[DivinityGod]:
        """Every god, in the game's order."""
        return [one for one in self.source.repo(DivinityGodRepo).as_list if isinstance(one, DivinityGod)]

    def god_file(self, one: DivinityGod) -> str:
        return GOD_FILES.get(spaced(one.name), spaced(one.name))

    def blessing_curve(self, one: DivinityGod) -> LevelCurve | None:
        """The blessing a level as the code applies it: a scaled one at its factor's low bound."""
        if one.blessing_scale_low is None:
            return one.blessing_curve
        low = LevelCurve.per_level(float(one.blessing_per_level) * float(one.blessing_scale_low))
        return None if low is None else low.model_copy(update={"formula": self._scaled_formula(one)})

    def _scaled_formula(self, one: DivinityGod) -> str:
        """The scaled blessing as the rule writes it, over ``L`` and :data:`BLESSING_FIELDS`' fields.

        Checked against the rule run for three characters (no efficiency, a middling one, a high one).

        Raises:
            FactMissing: The build holds no such rule, the gadget cannot write it, or the formula
                differs from the rule's.
        """
        god = self.gods().index(one)
        rule = needs(self.source.repo(DivinityGodRepo).rule(DIVINITY_BLESSING_RULE, "BlesssBonus"),
                     "the divinity_blessing_rule code fact")
        terms: dict[str, str | float] = {
            'engine.getCurrentSceneName().indexOf("Tutorial")': -1,
            f"Divinity[{28 + god}]": "L",
            f"CustomLists.h.GodsInfo[{god}][14]": float(one.blessing_per_level),
            **{term: field for term, (field, _label) in BLESSING_FIELDS.items()},
        }
        try:
            formula = check(folded(level_formula(rule.expression, terms, rule.inputs, (god, 0))))
        except RuleRefused as error:
            raise FactMissing(f"the blessing's formula cannot be written: {error}") from error
        characters: tuple[dict[str, float], ...] = ({}, {"allEfficiency": 30, "miningEfficiency": 200, "choppingEfficiency": 100, "totalStr": 3000,
                           "totalAgi": 2000, "totalWis": 1000}, {"allEfficiency": 100})
        level = 7
        for given in characters:
            fields = {field: float(given.get(field, 0)) for field, _label in BLESSING_FIELDS.values()}
            held: dict[str, Any] = {
                "Divinity": [0] * (28 + god) + [level],
                "CustomLists": {"h": {"GodsInfo": [[0] * 15] * god + [[0] * 14 + [float(one.blessing_per_level)]]}},
                "DNSM": {"h": {"AlchBubbles": {"h": {"MinEff": fields["miningEfficiency"],
                                                     "ChopEff": fields["choppingEfficiency"]}}}},
                'engine.getCurrentSceneName().indexOf("Tutorial")': -1,
                **{term: fields[field] for term, (field, _label) in BLESSING_FIELDS.items()
                   if not term.startswith("DNSM")},
            }
            try:
                game = rule.run(god, 0, bindings=held, with_statements=True)
            except RuleRefused as error:
                raise FactMissing(f"the blessing's rule does not run: {error}") from error
            drawn = at(formula, level, fields)
            if abs(drawn - game) > 1e-9 * max(1.0, abs(game)):
                raise FactMissing(f"the blessing's formula is {drawn} at {fields}, the game's {game}")
        return formula

    def blessing_values(self) -> dict[str, Any]:
        """The boxes the scaled blessing's formula reads, in the order the rule reads them."""
        return {"inputs": [{"name": field, "label": label} for field, label in BLESSING_FIELDS.values()]}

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

    def _god_rank_rows(self) -> list[dict[str, Any]]:
        return god_rank_rows(self.source)

    def max_level_values(self) -> dict[str, Any]:
        """What raises the blessings' max level past its base (:mod:`core.wiki.max_levels`)."""
        return {"blessing": self._blessing_max}

    def cost_format(self, one: DivinityGod) -> str:
        return COST_FORMATS.get(one.blessing_currency or "", "game")

    def cost_unit(self, one: DivinityGod) -> str | None:
        return COST_UNITS.get(one.blessing_currency or "")
