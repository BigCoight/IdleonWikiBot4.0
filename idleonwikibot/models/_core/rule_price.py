"""A rule on a repository's row, named, never restated: the writer and the page's range run it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model

#: What a rule's answer on a row holds beside it: the rule's name and the row's key.
RULE_NAMED = ("fact", "rule", "row")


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
    #: The name the formula writes that input as, where it is not its own: a row's own count the rule reads at
    #: a second slot (Infinite Resources' ``Holes[21][7]``) is still the row's ``L``.
    named: str | None = None
    #: The rule's other page inputs, at their values for this row (a Tome line's account level, at its unlock).
    page: dict[str, float] = {}

    def render(self) -> str:
        return f"{self.fact}.{self.rule}{tuple(self.arguments)} in {self.input}"


class RuleFormula(Model):
    """A row whose rule a page writes whole as formula text, every term the page sets by its name
    (`core.wiki.rule_notation.RuleNotation`).

    Named, not held, as a `RulePrice` is: the fact by its name and the branch, with the row's arguments.
    """

    fact: str
    rule: str
    arguments: list[float | str]
    #: Page inputs the row fixes at a number, where the rule reads more than the page sets: the
    #: character a page stands for, the one playing.
    bound: dict[str, float] = {}

    def render(self) -> str:
        return f"{self.fact}.{self.rule}{tuple(self.arguments)}"


class RulePick(Model):
    """A row's rule that picks one of the game's named choices (an animation), and the choice.

    ``row`` is the key of the row it was run on.
    """

    fact: str
    rule: str
    row: str
    picked: str

    class Meta:
        hide = ("row",)

    def render(self) -> str:
        return f"{self.fact}.{self.rule} on {self.row}: {self.picked}"


class RuleStep(Model):
    """A row's rule run with one save slot at a step (the well's opals bought, a villager's level).

    How far a page lists the steps is the page's; the repository holds only the rule and the slot.
    """

    fact: str
    rule: str
    arguments: list[float | str]
    #: The save slot a step sets: its attribute, and the numbers into it (a path names every slot under it).
    slot_attribute: str
    slot_path: list[int]
    #: The page input a step sets instead of a save slot (a count the game keeps outside the save).
    input: str | None = None
    #: How the screen draws the figure: the game's own ``Math`` call, by name.
    shown: str | None = None

    class Meta:
        #: Where the step goes, not what the game gives a player.
        hide = ("slot_attribute", "slot_path", "input")

    def render(self) -> str:
        return f"{self.fact}.{self.rule}{tuple(self.arguments)} by {self.slot_attribute}{self.slot_path}"


class RuleTotal(Model):
    """A row's rule summed over its page input, from 0 up to a bound the row holds (a cost to max)."""

    total: float

    def render(self) -> str:
        return f"{self.total:g}"


class RuleTested(Model):
    """A rule at one value its code tests its page input equal to (``101 == ArcadeUpg[t]``), or at a
    level a row holds."""

    #: The value tested, moved by the declaration's offset (the level a price buys is one past it).
    level: int
    value: float

    class Meta:
        match_on = "level"

    def render(self) -> str:
        return f"{self.level}: {self.value:g}"


class RuleAnswers(Model):
    """A rule's answers that move with one row's save slot (``Answered``), each written in the page input that
    moves it: a Lamp wish's bonuses."""

    answers: list[RulePrice]

    def render(self) -> str:
        return ", ".join(one.render() for one in self.answers)


class RuleTest(Model):
    """Whether a yes-or-no rule holds for a row, on a fresh account (`repos._core.declared.Tested`).

    ``row`` is the key of the row it was run on.
    """

    fact: str
    rule: str
    row: str
    holds: bool

    class Meta:
        hide = ("row",)

    def render(self) -> str:
        return f"{self.fact}.{self.rule} on {self.row}: {'yes' if self.holds else 'no'}"


class RuleValue(Model):
    """A rule's number for a row, on a fresh account (`repos._core.declared.Valued`).

    ``row`` is the key of the row it was run on, or the rule's name where it runs on none.
    """

    fact: str
    rule: str
    row: str
    value: float

    class Meta:
        hide = ("row",)

    def render(self) -> str:
        return f"{self.fact}.{self.rule} on {self.row}: {self.value:g}"
