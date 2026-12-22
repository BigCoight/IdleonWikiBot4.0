"""A build's logic pages, written once per bundle, names and code (:mod:`core.store.kept_outputs`).

The pages are a function of the bundle, of the sections the annotator names things from, and of the code. Only
the two indexes name the build, so they are written each time, and an update and the comparison that derives
the same bundle again share the rest.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from pydantic import BaseModel

from idleonwikibot.core.extract.runner import MANIFEST
from idleonwikibot.core.logic import handler_pages, markdown
from idleonwikibot.core.logic.handlers import records_of_handlers
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.fingerprint import digest_bytes
from idleonwikibot.core.store.kept_outputs import folder_digest, kept

#: What starts the server's sections, which only a build the server was read beside holds.
SERVER = "_server_"


#: What is written beside the page of each function.
BESIDE_PAGES = ("index", "rules", "residue")


class _RulePages(BaseModel):
    """What the rules' index counts."""

    counts: list[tuple[str, int]]
    residue: int


class _HandlerPages(BaseModel):
    """What the handlers' index counts."""

    counts: dict[str, int]


class KeptLogic:
    """One build's logic, deciphered only where it is not kept."""

    def __init__(self, label: str, source: bytes, sections: Path, decipherer: Callable[[], Decipherer]) -> None:
        self.label = label
        self.decipherer = decipherer
        self._inputs = (digest_bytes(source), folder_digest(sections, leaving=_unread(sections)))

    def rules(self, destination: Path) -> int:
        """Write the rule pages and their records; how many files were written."""
        files: list[Path] = []

        def work() -> tuple[list[Path], _RulePages]:
            pages = markdown.write_pages(destination, self.decipherer())
            return pages.files, _RulePages(counts=pages.counts, residue=pages.residue)

        report = kept("rules", self._inputs, (markdown.__name__, __name__), destination, _RulePages, work)
        markdown.write_index(self.label, destination, markdown.Pages(files, report.counts, report.residue))
        return len(report.counts) + len(BESIDE_PAGES)

    def handlers(self, destination: Path, workers: int | None = None) -> None:
        """Write the handler pages and their records."""

        def work() -> tuple[list[Path], _HandlerPages]:
            files, counts = handler_pages.write_behaviours(destination, records_of_handlers(self.decipherer(), workers))
            return files, _HandlerPages(counts=counts)

        report = kept("handlers", self._inputs, (handler_pages.__name__, __name__), destination, _HandlerPages, work)
        handler_pages.write_handler_index(self.label, destination, report.counts)


def _unread(sections: Path) -> set[str]:
    """The files beside the sections the logic does not read: the manifest, which names the build, and the
    server's, which a derivation from the bundle alone does not have."""
    return {MANIFEST, *(one.name for one in sections.glob(f"{SERVER}*"))}
