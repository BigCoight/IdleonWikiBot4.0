"""Every term the stat formulas read, by the game code it is: what reads which repository's rows."""

from __future__ import annotations

from idleonwikibot.core.bonuses.code_keys import code_key
from idleonwikibot.core.bonuses.code_lists import code_lists
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import (
    STAT_FORMULAS,
    StatFormulasRecord,
    StatRule,
)
from idleonwikibot.models.overrides.names.bonus_terms import (
    BonusTermsFile,
)
from idleonwikibot.models.plumbing.bonus_index.bonus_term import BonusTerm
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import all_repositories, section_readers


class BonusTermRepo(Repository[BonusTerm]):
    """``overrides/names/bonus_terms.toml``'s sources, keyed by kind and place in
    the file (``source 0``). One place for what the stat formulas' code reads, exported so a build that
    changes it shows in the changelog; its rows are to be read from the called functions' code where
    a fact can read them, the file keeping only the rest."""

    sections = ()
    place = Place("Bonus Index")
    source = "hand"

    def build(self) -> None:
        held = override_file(BonusTermsFile)
        record, readers = self.fact(STAT_FORMULAS), list_readers()
        for at, source in enumerate(held.source):
            if self._shown(f"source {at}", source.evidence):
                rule = _rule(record, source.call, source.dispatch or source.call)
                lists = code_lists(rule.code) if rule is not None else frozenset[str]()
                # A term reading its rows through another list (a stamp's key in StampBonusIndex, its row
                # an item) is not shown by its list alone, and stays the file's until its model reads it.
                read = bool(lists) and source.repository in {name for one in lists for name in readers.get(one, ())}
                shown = code_key(record, source.call, source.dispatch, source.repository, source.slot, readers)                     if record is not None and source.call and source.key is None else None
                self.add(f"source {at}", BonusTerm.entered("source", source, lists, read, shown))

    def _shown(self, key: str, evidence: str) -> bool:
        """Whether the entry quotes the code that shows it; refused where it does not."""
        if not evidence:
            self.version.problem(f"bonus_terms {key}: needs evidence")
        return bool(evidence)


def _rule(record: StatFormulasRecord | None, call: str, key: str) -> StatRule | None:
    """The branch the term's call runs; none for a table or save term, or a build without the fact."""
    return record.rule(call, key) if record is not None and call else None


def list_readers() -> dict[str, set[str]]:
    """Each section's reading repositories, and the Combined repositories joining onto one of them."""
    joining: dict[str, set[str]] = {}
    for one in all_repositories():
        if issubclass(one, Combined):
            joining.setdefault(one.primary.__name__, set()).add(one.__name__)
    return {name: {*held, *(joined for one in held for joined in joining.get(one, set()))}
            for name, held in section_readers().items()}
