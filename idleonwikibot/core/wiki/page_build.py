"""One data page built inside a recorder, with everything needed to know later whether it still stands.

A page reads repositories, and through them sections, facts and other inputs of the build. The recorder notes
the page's own asks; the loader notes each repository's. :class:`PageResult` holds both, so a page built in
another process, or kept from an earlier run (:mod:`core.export.kept_work`), says the same about itself as one
built here.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable

from idleonwikibot.core.export.kept_work import Asked, Beneath, KeptWork, Work
from idleonwikibot.core.wiki.data_page import DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import FactMissing
from idleonwikibot.paths import CACHE_ROOT
from idleonwikibot.repos._core.read_inputs import JOIN
from idleonwikibot.repos._core.reads import Reads, recording
from idleonwikibot.repos._core.version import Version

#: Where pages are kept between runs.
KEPT = CACHE_ROOT / "pages"

#: What a refusal for a missing code fact opens with.
FACT_MISSING = "fact missing: "


class PageResult(Work):
    """What building one page gave: the page, or why there is none, and all it read."""

    page: dict[str, str] | None = None
    #: Why the page could not be built, or ``""``.
    refused: str = ""
    #: Whether that is a code fact the build lacks: a refusal that stands while what was read does.
    fact_missing: bool = False
    #: Each join of the source the page used (:attr:`Source.joins`), to what working it out read.
    joins: dict[str, Asked] = {}

    @property
    def data_page(self) -> DataPage | None:
        return None if self.page is None else DataPage(**self.page)

    @property
    def stands(self) -> bool:
        """Whether the same reads give the same result: any other failure may be the run's, not the build's."""
        return not self.refused or self.fact_missing

    def asks(self) -> list[Asked]:
        return [*super().asks(), *self.joins.values()]


def kept_pages(version: Version) -> KeptWork[PageResult]:
    """The pages kept for one build."""
    return KeptWork(version, KEPT, PageResult, (__name__,))


class PageBuilder:
    """Builds the pages of one source, one at a time."""

    def __init__(self, source: Source) -> None:
        self.source = source
        self.beneath = Beneath(source.loader)

    def build(self, run: Callable[[], DataPage]) -> PageResult:
        """Build one page and say what it read; a page that cannot be built says why."""
        reads = Reads()
        page, refused, fact_missing = _attempt(run, reads)
        joins = _joins_beneath(self.source, reads)
        # A join is told on its own: its use is no input of the build.
        below = self.beneath.reads({name for one in (reads, *joins.values()) for name in one.repositories})
        built = self.beneath.built(below)
        return PageResult(
            page=None if page is None else {"title": page.title, "text": page.text,
                                            "content_model": page.content_model, "filename": page.filename},
            refused=refused, fact_missing=fact_missing, asked=Asked.of(reads),
            joins={name: Asked.of(one) for name, one in joins.items()},
            repositories={name: Asked.of(one) for name, one in below.items()},
            modules={name: type(one).__module__ for name, one in sorted(built.items())},
            models=sorted({module for one in built.values() for module in self.beneath.models(one)}),
        )


def _attempt(run: Callable[[], DataPage], reads: Reads) -> tuple[DataPage | None, str, bool]:
    """The page, or why there is none and whether that is a missing code fact."""
    try:
        with recording(reads):
            return run(), "", False
    except FactMissing as error:
        return None, f"{FACT_MISSING}{error}", True
    except Exception as error:  # noqa: BLE001 -- any failure of one subject is that page's refusal
        return None, f"{type(error).__name__}: {error}", False


def _joins_beneath(source: Source, reads: Reads) -> dict[str, Reads]:
    """What working out each join ``reads`` used read, and each join those used."""
    found: dict[str, Reads] = {}
    waiting = joins_of(reads.inputs)
    while waiting:
        name = waiting.pop()
        if name in source.joins and name not in found:
            found[name] = source.joins[name]
            waiting += joins_of(source.joins[name].inputs)
    return found


def joins_of(inputs: Iterable[str]) -> list[str]:
    """The source's joins among what was read, by name, in order."""
    return sorted(one.removeprefix(JOIN) for one in inputs if one.startswith(JOIN))
