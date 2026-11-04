"""The handler browser: the game's handlers that read its tables, beside the rules.

The same page as the rule browser, reading a different record set. Handlers are
not archived: the archive keeps what cannot be fetched again, and a handler is
re-derived from the archived bundle by ``update`` or ``logic --markdown``. So
this reads the
export, ``generated/exported/<label>/logic/_handlers.json``, and offers the
captures that have one.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.app.views.common import _section_destination, picker_versions
from idleonwikibot.core.logic.handlers import HANDLERS_FILE, load_handlers
from idleonwikibot.core.logic.highlight import classify, to_app
from idleonwikibot.core.logic.layout import wrap as lay_out
from idleonwikibot.core.logic.markdown import WRAP
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry


@dataclass(frozen=True, slots=True)
class HandlerView:
    """One handler, shaped as the rule browser's script reads a rule.

    ``function`` is the behaviour class, which is what the page groups by;
    ``residue`` and ``follows_on_to`` are empty and kept so the one script
    serves both pages.
    """

    name: str
    function: str
    key: str
    formula: str
    calls: list[str]
    state: list[str]
    params: list[str]
    tables: list[str]
    formula_html: str = ""
    residue: list[str] = field(default_factory=list)
    follows_on_to: list[str] = field(default_factory=list)


def handler_versions(archive: Archive, exported_root: Path) -> list[VersionEntry]:
    """The captures whose export holds handlers, newest build first."""
    return [
        entry
        for entry in picker_versions(archive)
        if generated_files.exists(exported_root / entry.label / "logic" / HANDLERS_FILE)
    ]


def handler_label(archive: Archive, exported_root: Path, label: str | None) -> str | None:
    """The capture a request means: the one named, else the newest with handlers."""
    if label:
        archive.by_label(label)
        return label
    offered = handler_versions(archive, exported_root)
    return offered[0].label if offered else None


def handler_views(archive: Archive, exported_root: Path, label: str) -> list[HandlerView]:
    """Every handler of one capture, ready for client-side search.

    Raises:
        FileNotFoundError: If that capture's handlers were never written, with
            the command that writes them.
    """
    records = load_handlers(label, exported_root)
    where = _section_destination(archive.by_label(label))
    views = []
    for name, record in sorted(records.items()):
        behaviour, _, event = name.partition(".")
        formula = lay_out(record.formula, deep=True, width=WRAP)
        views.append(
            HandlerView(
                name=name,
                function=behaviour,
                key=event,
                formula=formula,
                calls=record.calls,
                state=record.state,
                params=record.params,
                tables=record.tables,
                formula_html="\n".join(
                    to_app(classify(line), where) for line in formula.splitlines()
                ),
            )
        )
    return views
