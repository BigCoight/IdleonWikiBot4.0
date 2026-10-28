"""A rule's value on a row, as a declared repository holds it: the rule named, never restated."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class RulePrice(Model):
    """A row's rule, written by the formula writer as a calculator formula in the page's input.

    The rule is named, not held: the fact by its name and the branch, with the row's arguments, so a
    change to the rule shows on the rule, not on every row. Every term it reads comes from the build,
    the fresh-account profile and the rules it calls (``context/decisions/rule-environment.md``).
    """

    fact: str
    rule: str
    arguments: list[float | str]
    #: The page's input the formula is written in (``L``, ``gambitPoints``).
    input: str
    #: The rule's value with the input at its start (the first level's price, no points yet).
    first: float

    def render(self) -> str:
        return f"{self.fact}.{self.rule}{tuple(self.arguments)} = {self.first:g}"


class RuleStep(Model):
    """A rule's value with one save slot at one step (the well's opals bought, a villager's level)."""

    arguments: list[float | str]
    step: int
    #: As the screen draws it, where the declaration says how.
    value: float

    def render(self) -> str:
        return f"{tuple(self.arguments)} at {self.step}: {self.value:g}"
