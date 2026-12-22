"""Write the handlers that read the game's tables as pages beside the rules.

``logic/handlers/`` holds one page per behaviour class and an index, and
``logic/_handlers.json`` the records the app reads. The rule pages, the rule
index and ``_rules.json`` are not touched: a handler stands beside the rules and
is never counted as one (decision 257).
"""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from idleonwikibot.core.logic.handlers import (
    HandlerRecord,
    records_of_handlers,
    write_handlers,
)
from idleonwikibot.core.logic.layout import wrap as lay_out
from idleonwikibot.core.logic.markdown import WRAP, anchor, painted
from idleonwikibot.core.logic.report import Decipherer

#: The folder the pages go in, under a version's `logic/`.
PAGES = "handlers"


def write_handler_export(
    version: str, destination: Path, decipherer: Decipherer, workers: int | None = None
) -> list[Path]:
    """Render every handler that reads the game's tables and write it out.

    Args:
        workers: Processes rendering at once; ``1`` renders every one here.

    Returns:
        The paths written: the index first, then each page, then the records.
    """
    records = records_of_handlers(decipherer, workers)
    return write_handler_pages(version, destination, records)


def write_handler_pages(
    version: str, destination: Path, records: dict[str, HandlerRecord]
) -> list[Path]:
    """The index, one page per behaviour class, and ``_handlers.json``."""
    files, counts = write_behaviours(destination, records)
    return [write_handler_index(version, destination, counts), *files]


def write_handler_index(version: str, destination: Path, counts: dict[str, int]) -> Path:
    """Write the index of the handler pages, the one file that names the build."""
    index = destination / PAGES / "README.md"
    index.write_text(index_page(version, counts), encoding="utf-8")
    return index


def write_behaviours(destination: Path, records: dict[str, HandlerRecord]) -> tuple[list[Path], dict[str, int]]:
    """One page per behaviour class, and ``_handlers.json``: the files, and each behaviour's handlers counted."""
    folder = destination / PAGES
    folder.mkdir(parents=True, exist_ok=True)
    by_behaviour: dict[str, list[tuple[str, HandlerRecord]]] = defaultdict(list)
    for name, record in sorted(records.items()):
        behaviour, _, event = name.partition(".")
        by_behaviour[behaviour].append((event, record))
    written: list[Path] = []
    for behaviour, handlers in sorted(by_behaviour.items()):
        page = folder / f"{behaviour}.md"
        page.write_text(behaviour_page(behaviour, handlers), encoding="utf-8")
        written.append(page)
    written.append(write_handlers(records, destination))
    return written, {behaviour: len(handlers) for behaviour, handlers in by_behaviour.items()}


def behaviour_page(behaviour: str, handlers: list[tuple[str, HandlerRecord]]) -> str:
    """One behaviour class's handlers, each with the table columns it reads."""
    lines = [
        f"# {behaviour}",
        "",
        f"{len(handlers)} handler{'' if len(handlers) == 1 else 's'} that read the "
        "game's tables, rewritten from the game bundle. They do what the game does "
        "when the event fires; they are not rules and compute no answer.",
        "",
        "[← index](README.md)",
        "",
    ]
    lines += [f"- [{event}](#{anchor(event)})" for event, _ in handlers]
    lines += ["", "---", ""]
    for event, record in handlers:
        lines += [f"### {event}", ""]
        if record.params:
            lines += ["**Inputs:** " + ", ".join(f"`{p}`" for p in record.params), ""]
        if record.tables:
            lines += ["**Tables:** " + ", ".join(f"`{t}`" for t in record.tables), ""]
        lines += [*painted(lay_out(record.formula, deep=True, width=WRAP)), ""]
        if record.calls:
            lines.append("**Uses:** " + ", ".join(f"`{c}`" for c in record.calls) + "  ")
        if record.state:
            lines.append("**Reads:** " + ", ".join(f"`{s}`" for s in record.state) + "  ")
        lines.append("")
    return "\n".join(lines)


def index_page(version: str, counts: dict[str, int]) -> str:
    """The README that fronts one version's handlers."""
    total = sum(counts.values())
    lines = [
        "# Handlers that read the game's tables",
        "",
        f"Rewritten from the game bundle, version **{version}**.",
        "",
        "What the game does when something happens -- a screen drawn, a purchase",
        "made, a scene set up -- wherever that code reads a shipped table. These",
        "stand beside the rules in `../` and are not rules: they compute no answer,",
        "and no check runs them. Each lists the table columns it reads as",
        "`Section[column]`, `*` for a computed index.",
        "",
        "| Behaviour | Handlers |",
        "| --- | ---: |",
    ]
    for behaviour, handlers in sorted(counts.items()):
        lines.append(f"| [{behaviour}]({behaviour}.md) | {handlers} |")
    lines += ["", f"**{total} handlers across {len(counts)} behaviours.**", ""]
    return "\n".join(lines)
