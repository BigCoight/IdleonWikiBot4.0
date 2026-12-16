"""A stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


@dataclass(frozen=True, slots=True)
class BonusKey:
    """One bonus: a row, the effect of it a formula reads (``slot``), and the game's words for that effect."""

    repository: str
    key: str
    slot: int | None
    text: str

    @property
    def listed(self) -> str:
        """The bonus's key in the bonus index: its row, the slot the grant reads and the game's words."""
        return " | ".join((self.repository, self.key, "" if self.slot is None else str(self.slot), self.text))


class StatBonusGrant(Model):
    """One game row a stat's formula reads, by the key the formula reads it by.

    ``term`` is the formula's own term (``StampBonusOfTypeX('BaseMinEff')``), so a
    reader can find it in the stat's rule; ``repository`` and ``key`` are the
    row it reads. ``text`` is the game's words for the effect this term reads,
    from the field ``bonus_terms.toml`` names: an item read for its misc stat
    says "10% Mining Efficincy", not its description. **It is never rewritten**;
    filling its marks is the page's work.
    """

    #: The repository the row is in, which is the game's system it belongs to.
    repository: str
    #: The row's key within that repository.
    key: str
    #: What a player sees the row called.
    name: str
    #: Which of the row's effects the formula reads, where the row has several:
    #: a post office box's bonus 0-2, a prayer's bonus (0) or curse (1).
    slot: Count | None = None
    #: The term of the formula, as :mod:`core.bonuses.terms` writes it.
    term: str
    #: The game's words for the effect, marks and all; "" where the row has none.
    text: str = ""
    #: The game's words for the key the term reads through another table (an ``IDforETCbonus`` row's);
    #: "" where it reads through none.
    term_words: str = ""
    #: The term sits inside a ``1 + (…)/100`` factor of the formula: it scales
    #: the stat by a percentage instead of adding to it (``% AGI`` against
    #: ``Base AGI``). Read from the formula's arithmetic, never from the text.
    percent: bool = False
    #: The unnamed rule of the stat's formula the row was read in
    #: (``Holes2.Cglunko_DR`` inside Drop Rate); "" where the stat reads it itself.
    via: str = ""
    #: The argument the stat's formula reads ``via`` with, where that rule is a
    #: whole block branching on it inside (``TalentEnh(79)`` gives ``79``); ""
    #: otherwise.
    via_argument: str = ""
    #: Where the term counts, a :class:`StatBonusPlace` id of its stat; ""
    #: wherever the stat does. A term the formula reads in two places is two
    #: grants.
    where: str = ""
    #: The monsters it counts against, where the formula says: ``boss``,
    #: ``worship``, ``bug nest``; "" for any.
    target: str = ""
    #: How the term stacks in this stat, each place it is read
    #: (:mod:`core.bonuses.stacking`): ``added``, ``percent``, ``percent group``,
    #: ``multiplier``, ``multiplier group``, ``cap``, ``floor``, ``power``,
    #: ``gate``, or ``unclassified``.
    stacks: list[str] = []
    #: Where it is summed with others into one factor, that sum's place in the
    #: formula: the grants of a stat sharing it are one group. "" otherwise.
    group: str = ""
    #: Its factor divides the stat rather than multiplying it.
    divides: bool = False
    #: The number the formula multiplies the term by where it reads it: 0.4 for
    #: ``.4 * VaultUpgBonus(10)``. 1 where none, or where its places differ.
    scale: float = 1.0

    @property
    def bonus(self) -> BonusKey:
        """The bonus the grant reads."""
        return BonusKey(self.repository, self.key, self.slot, self.text)
    #: The stat this row's amount is part of the equipment total of (``STR``):
    #: the row carries the stat as a field, and the game sums that field over
    #: what the character wears; "" for any other grant.
    equipment: str = ""
    #: Where the term's value goes, on a stat built from what a rule stores
    #: instead of what it returns (``SkillLevelsMAX[10]``); "" otherwise.
    into: str = ""
    #: The game's name for what ``into`` names (the talent whose max level it
    #: raises); "" where the game has none.
    into_name: str = ""

    class Meta:
        match_on = "term"
        title = "name"
        hide = ("repository", "key", "slot", "term")
        qualify = "repository"

    def render(self) -> str:
        return f"{self.name} ({self.repository})"

    def through(self, via: str, argument: str, inside: bool, where: str, target: str) -> StatBonusGrant:
        """The grant as a stat reads it through the unnamed rule ``via`` of its formula (with ``argument``):
        a percentage where either reads it inside one, in ``where`` and against ``target`` where the
        stat says, else where the rule does."""
        changed: dict[str, object] = {"via": via, "via_argument": argument, "percent": self.percent or inside,
                                       "where": where or self.where, "target": target or self.target}
        return self.model_copy(update=changed)

    def placed(self, where: str, target: str, stacks: list[str], group: str, divides: bool,
               scale: float = 1.0) -> StatBonusGrant:
        """The grant where its term counts, the monsters it counts against, how it stacks there, and the number
        the formula multiplies it by."""
        changed: dict[str, object] = {"where": where, "target": target, "stacks": stacks, "group": group,
                                       "divides": divides, "scale": scale}
        return self.model_copy(update=changed)

    def stored_in(self, into: str) -> StatBonusGrant:
        """The grant as a value the rule stores into ``into`` rather than returns."""
        changed: dict[str, object] = {"into": into, "stacks": ["stored"]}
        return self.model_copy(update=changed)

    def named_into(self, name: str) -> StatBonusGrant:
        """The grant with the game's name for what its ``into`` names."""
        changed: dict[str, object] = {"into_name": name}
        return self.model_copy(update=changed)

    def stored_index(self, store: str) -> str | None:
        """The index the grant stores into within ``store`` (``SkillLevelsMAX[10]`` gives ``10``); None for
        another store's."""
        prefix = f"{store}["
        return self.into[len(prefix):-1] if self.into.startswith(prefix) and self.into.endswith("]") else None


class StatBonusTerm(Model):
    """A term of a stat's formula that reaches no row, and why."""

    term: str
    #: ``no source``: no entry in ``bonus_terms.toml`` describes the term.
    #: ``no row``: one does, and no row of its repository has the key.
    #: ``computed key``: the key is computed while the game runs.
    reason: str
    #: How the term stacks in the stat, as a grant's ``stacks``: a term whose
    #: row cannot be named still has a place in the formula.
    stacks: list[str] = []

    class Meta:
        match_on = "term"

    def render(self) -> str:
        return f"{self.term}: {self.reason}"


class StatBonusPlace(Model):
    """A place where the stat's formula counts other terms, or none.

    Read from the guards of the formula's code (:mod:`core.bonuses.places`).
    """

    #: ``dungeon``, ``dungeon 2``, ``cavern 17``, ``map 306``, ``maps 100-150``.
    id: str
    #: ``dungeon``, ``cavern``, ``map`` or ``maps``.
    kind: str
    #: The dungeon's number, the cavern's index, the map's number, or the first
    #: map of a range.
    start: int | None = None
    #: One past the last map of a range.
    end: int | None = None
    #: The game's name for it: a map's display name, a cavern's; "" for a
    #: dungeon or a range of maps.
    name: str = ""
    #: The formula sets the stat here without the terms that count elsewhere:
    #: in The Cove Drop Rate is the Cove's upgrades alone. False: these terms
    #: count here on top of the rest.
    replaces: bool = False
    #: The number the formula sets the stat to here, where it sets a number.
    fixed: float | None = None
    #: The named stats the formula reads here (LUK, for Drop Rate in a dungeon).
    includes: list[str] = []

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.id}{' (replaces)' if self.replaces else ''}"


class StatBonusTarget(Model):
    """The monsters some of the stat's terms count against, and the named stats
    the formula reads only for them (WIS, in the damage dealt to a boss)."""

    #: ``boss``, ``worship`` or ``bug nest``; a grant's ``target`` names one.
    id: str
    includes: list[str] = []

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return self.id


class StatBonus(Model):
    """One stat and every game row its formula reads.

    A stat is a rule of the game's code (``SkillStats.MiningEfficiency``) in
    which two or more terms read game rows. ``grants`` are the rows its formula
    reads, those of the unnamed rules it reads included (``via``); ``includes``
    are the named stats it reads (Mining Efficiency reads All Skill Efficiency),
    whose grants are theirs and are not repeated here. ``includes`` are those
    read wherever the stat counts; a place's own are on the place.
    """

    #: The rule, ``<block>.<branch>``.
    id: str
    #: What a player calls it, from ``overrides/names/stat_names.toml``. None
    #: for a stat nobody has named yet.
    name: str | None = None
    grants: list[StatBonusGrant] = []
    includes: list[str] = []
    unresolved: list[StatBonusTerm] = []
    #: Where the formula counts other terms than everywhere else; a grant's
    #: ``where`` names one.
    places: list[StatBonusPlace] = []
    #: The monsters some terms count against; a grant's ``target`` names one.
    targets: list[StatBonusTarget] = []

    class Meta:
        match_on = "id"
        hide = ("id",)

    def render(self) -> str:
        return f"{self.name or self.id}: {len(self.grants)} grants"
