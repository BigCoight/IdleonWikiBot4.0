"""Every term the stat formulas read, by the game code it is: what reads which repository's rows."""

from __future__ import annotations

from idleonwikibot.models.overrides.names.bonus_terms import (
    BonusTermsFile,
    BonusTermsSource,
    BonusTermsTotal,
    BonusTermsWorking,
)
from idleonwikibot.models.plumbing.bonus_index.bonus_term import BonusTerm
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place


class BonusTermRepo(Repository[BonusTerm]):
    """``overrides/names/bonus_terms.toml``'s sources, totals and working terms, keyed by kind and place in
    the file (``source 0``). One place for what the stat formulas' code reads, exported so a build that
    changes it shows in the changelog; its rows are to be read from the called functions' code where
    a fact can read them, the file keeping only the rest."""

    sections = ()
    place = Place("Bonus Index")
    source = "hand"

    def build(self) -> None:
        held = override_file(BonusTermsFile)
        for at, source in enumerate(held.source):
            self._entered("source", at, source, source.evidence)
        for at, total in enumerate(held.total):
            self._entered("total", at, total, total.evidence)
        for at, working in enumerate(held.working):
            self._entered("working", at, working, working.reason)

    def _entered(self, kind: str, at: int, entry: BonusTermsSource | BonusTermsTotal | BonusTermsWorking,
                 shown_by: str) -> None:
        """One entry of the file, refused where nothing shows it in the game's code."""
        if not shown_by:
            self.version.problem(f"bonus_terms {kind} {at}: needs evidence or a reason")
            return
        self.add(f"{kind} {at}", BonusTerm.entered(kind, entry))
