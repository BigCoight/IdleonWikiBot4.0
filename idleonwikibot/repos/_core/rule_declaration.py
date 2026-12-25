"""One declaration for a rule a repository runs: :class:`Rule`, with a :class:`Mode` naming what the page input does.

A declared repository names its rule and the repository whose rows it runs on, and nothing else::

    class FountainPriceRepo(PricedRepo):
        place = Place("The Caverns", "Fountain")
        declared = Rule(CAVERNS_SHOP_COSTS, "Cost_FountainUPG", over=FountainUpgradeRepo, mode=Mode.PRICED)

Each mode's repository kind builds it (:mod:`repos._core.declared`, :mod:`repos._core.levelled`); a join names
the declaration alone and the kind is made for it (:mod:`repos._core.rule_joins`).
"""

from __future__ import annotations

import dataclasses
from collections.abc import Mapping
from dataclasses import KW_ONLY, dataclass
from enum import Enum
from typing import Literal

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.facts._core.rules import Rules

#: How a screen draws a rule's figure: the game's own ``Math`` call, by name.
Shown = Literal["round", "floor", "ceil"]

#: The page input a row's own level or count is written as.
LEVEL = "L"


class Mode(Enum):
    """What a rule's page input does: the one value of a run not read from the game.

    Reads:
        Nothing: it is named on a `Rule`.
    Gives:
        ``PRICED`` the rule's formula, the input left open; ``AT`` its value at the row's ``field``; ``SUMMED`` its
        values summed from 0 up to the row's ``field``; ``TESTED`` its value at each input its code tests equal to;
        ``STEPPED`` its value with a save slot (``field``, by save name) at each step a page samples (`Sampled`);
        ``HOLDS`` whether it answers yes on each row, ``VALUED`` its number on each row (or once with no ``over``),
        both on a fresh account with ``terms`` bound to the row's fields.
    Use when:
        Declaring a `Rule`: the mode is the one part that differs between a cost formula, a value at a level, a cost
        to max, the game's tested levels and a table over levels.
    Not when:
        The rule answers several inputs of a row at once (`Answered`).
    Example:
        ``Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",), mode=Mode.SUMMED,
        field="max_level")``.
    """

    PRICED = "priced"
    AT = "at"
    SUMMED = "summed"
    TESTED = "tested"
    STEPPED = "stepped"
    HOLDS = "holds"
    VALUED = "valued"


#: The modes that run on the rows of ``over``, and the ones that need ``field``.
_OVER = frozenset({Mode.PRICED, Mode.AT, Mode.SUMMED, Mode.HOLDS})
_FIELD = frozenset({Mode.SUMMED})
#: The modes that may set a page input from each row's own field (``page_from``).
_FROM_ROW = frozenset({Mode.PRICED, Mode.AT})
#: The modes that bind the terms a rule reads to a row's fields, run on a fresh account.
_BOUND = frozenset({Mode.HOLDS, Mode.VALUED})


@dataclass(frozen=True, slots=True)
class Rule:
    """A rule a repository runs, on each row of ``over`` or once with ``arguments``, its page input as ``mode`` says.

    ``args`` names the row fields the rule takes, only where its arguments pick no section row (a row's arguments
    are otherwise its key's positions); ``arguments`` are the literal ones after the row's. ``field`` is the row
    field the mode reads (``AT``: the level; ``SUMMED``: the bound) or, for ``STEPPED``, the save slot by name, only
    where the rule reads several by number. ``input`` is the page input, where it is not the row's level ``L``;
    ``page`` sets the rule's other page inputs (a stamp past its floor); ``page_from`` sets one from each row's own
    field, by input (``{"accountLevel": "unlock_level"}``: a Tome line priced at the level it unlocks at); ``page_by``
    one whose name a row field holds, with its value in another (each companion row setting its own input). ``offset`` moves a ``TESTED`` row's key;
    ``slot_by`` is the row field that picks a ``STEPPED`` row's own slot under one read at a worked-out index.
    ``terms`` binds each game term a ``HOLDS`` or ``VALUED`` rule reads to a row field (``("t", "id")``); a row with
    any of them empty has no answer and no row.

    Reads:
        A rules fact's rule, and the repository whose rows it runs on (``over``) with the fields ``args`` and
        ``field`` name.
    Gives:
        Per ``mode``: a formula (``RulePrice``), a value per row (``RuleTested``), a total per row (``RuleTotal``),
        a row per tested level (``RuleTested``), a step per sampled level (``RuleStep``), a yes or no per row
        (``RuleTest``) or a number per row (``RuleValue``).
    Use when:
        A row's cost, value or table is a rule the game runs; the page shows its formula, a value or a table.
    Not when:
        The rule answers several inputs of a row at once (`Answered`), or the game holds the value in data (`Section`).
    Example:
        ``Join(Rule(ARCADE_COST, "ArcadeCost", over=ArcadeShopBonusRepo, args=("index",), mode=Mode.PRICED),
        into="cost")``; ``declared = Rule(CAVERN_RULES, "HoundNextOpalScoreReq", shown="round", mode=Mode.STEPPED)``.
    """

    fact: Fact[Rules]
    rule: str
    _: KW_ONLY
    mode: Mode
    over: type | None = None
    args: tuple[str, ...] | None = None
    arguments: tuple[float | str, ...] = ()
    shown: Shown | None = None
    field: str | None = None
    input: str | None = None
    page: Mapping[str, float] = dataclasses.field(default_factory=dict[str, float])
    page_from: Mapping[str, str] = dataclasses.field(default_factory=dict[str, str])
    #: The row field naming one page input, and the row field holding its value: each row sets its own input.
    page_by: tuple[str, str] | None = None
    offset: int = 0
    slot_by: str | None = None
    terms: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        if self.mode in _OVER and self.over is None:
            raise TypeError(f"{self.rule}: a {self.mode.name.lower()} rule runs on the rows of over=")
        if self.mode is Mode.TESTED and self.over is not None:
            raise TypeError(f"{self.rule}: a tested rule runs once, on no rows")
        if (self.page_from or self.page_by) and self.mode not in _FROM_ROW:
            raise TypeError(f"{self.rule}: only a priced or at rule sets a page input from its row (page_from=)")
        if self.terms and self.mode not in _BOUND:
            raise TypeError(f"{self.rule}: only a holds or valued rule binds terms to its row (terms=)")
        if self.mode in _FIELD and self.field is None:
            raise TypeError(f"{self.rule}: a {self.mode.name.lower()} rule names the row field it reads (field=)")

    @property
    def page_input(self) -> str:
        """The page input the mode sets or leaves open: ``input``, else the row's level."""
        return self.input or LEVEL
