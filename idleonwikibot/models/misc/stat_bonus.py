"""A stat the game computes, and the game rows its formula reads."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Count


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
    #: The term sits inside a ``1 + (…)/100`` factor of the formula: it scales
    #: the stat by a percentage instead of adding to it (``% AGI`` against
    #: ``Base AGI``). Read from the formula's arithmetic, never from the text.
    percent: bool = False
    #: The unnamed rule of the stat's formula the row was read in
    #: (``Holes2.Cglunko_DR`` inside Drop Rate); "" where the stat reads it itself.
    via: str = ""

    class Meta:
        match_on = "term"
        title = "name"
        hide = ("repository", "key", "slot", "term")
        qualify = "repository"

    def render(self) -> str:
        return f"{self.name} ({self.repository})"


class StatBonusTerm(Model):
    """A term of a stat's formula that reaches no row, and why."""

    term: str
    #: ``no source``: no entry in ``bonus_terms.toml`` describes the term.
    #: ``no row``: one does, and no row of its repository has the key.
    #: ``computed key``: the key is computed while the game runs.
    reason: str

    class Meta:
        match_on = "term"

    def render(self) -> str:
        return f"{self.term}: {self.reason}"


class StatBonus(Model):
    """One stat and every game row its formula reads.

    A stat is a rule of the game's code (``SkillStats.MiningEfficiency``) in
    which two or more terms read game rows. ``grants`` are the rows its formula
    reads, those of the unnamed rules it reads included (``via``); ``includes``
    are the named stats it reads (Mining Efficiency reads All Skill Efficiency),
    whose grants are theirs and are not repeated here.
    """

    #: The rule, ``<block>.<branch>``.
    id: str
    #: What a player calls it, from ``overrides/names/stat_names.toml``. None
    #: for a stat nobody has named yet.
    name: str | None = None
    grants: list[StatBonusGrant] = []
    includes: list[str] = []
    unresolved: list[StatBonusTerm] = []

    class Meta:
        match_on = "id"

    def render(self) -> str:
        return f"{self.name or self.id}: {len(self.grants)} grants"
