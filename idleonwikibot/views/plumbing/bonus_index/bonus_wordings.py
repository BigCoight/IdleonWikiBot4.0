"""The wiki's words for bonus rows whose screen draws none (``bonus_systems.toml``'s ``[[wording]]``),
by the row each names, and what a row's count is called."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.field_reads import dumped_as_written
from idleonwikibot.models.overrides.wiki.bonus_systems import (
    BonusSystemsFile,
    BonusSystemsWording,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.registry import by_name
from idleonwikibot.repos._core.view import View

#: The game's mark for the count a screen draws in a line beside the value.
COUNT = "]"


class BonusWording(Model):
    """A row's wiki words: ``text`` where its screen draws none, what its curve grows with (``counter``),
    and the count it is fixed at where it is a switch (``at``)."""

    text: str = ""
    counter: str = ""
    at: float | None = None

    def words(self, own: str) -> str:
        """The row's words: its own, the count the screen draws (``]``) named by ``counter``; the wiki's
        ``text`` where it has none."""
        if not own:
            return self.text
        return own.replace(COUNT, f"({self.counter})") if self.counter else own

    def counting(self, curve: CountedCurve | None) -> CountedCurve | None:
        """``curve`` growing with ``counter``, where both are given."""
        if curve is None or not self.counter:
            return curve
        return CountedCurve(curve=curve.curve, counter=self.counter, offset=curve.offset)


def matches(entry: BonusSystemsWording, row: Mapping[str, object]) -> bool:
    """Whether ``row`` (as its export writes it) holds every ``field=value`` of the entry's ``where``."""
    tests = [one.strip().partition("=") for one in entry.where.split(",")]
    return all(str(row.get(field)) == value for field, _, value in tests)


class BonusWordings(View[BonusWording]):
    """Each row a ``[[wording]]`` entry names, keyed ``{repository}|{key}``."""

    sections = ()
    place = Place("Bonus Index")
    source = "hand"

    def build(self) -> None:
        loader = Loader.for_version(self.version)
        for entry in override_file(BonusSystemsFile).wording:
            for key, row in loader.get(by_name(entry.repository)).items():
                if matches(entry, dumped_as_written(row)):
                    self.add(f"{entry.repository}|{key}", BonusWording(text=entry.text, counter=entry.counter, at=entry.at))
