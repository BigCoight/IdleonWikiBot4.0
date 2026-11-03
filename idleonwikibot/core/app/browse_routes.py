"""The app's browsers: a build's rules, handlers, data and sections, and the review of its rows."""

from __future__ import annotations

import json
from dataclasses import asdict
from http import HTTPStatus
from typing import Any

from idleonwikibot.core.app import handlers_view, preparing
from idleonwikibot.core.app.render import html as _html
from idleonwikibot.core.app.render import json_bytes as _json
from idleonwikibot.core.app.views.changelog import colour_key
from idleonwikibot.core.app.views.common import picker_versions, resolve_label
from idleonwikibot.core.app.views.data import linked_rules_by_repo
from idleonwikibot.core.app.views.review import review_context
from idleonwikibot.core.app.views.rules import (
    repositories_for_section,
    rule_browser_context,
)
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact

#: How much of a section no repository reads the data page draws.
RAW_ROWS = 500

RAW_TEXT = 200_000

#: Wider than this, with fewer rows than columns, a section is drawn turned.
RAW_WIDE = 12


class BrowseRoutes(WorkRoutes):
    """``/rules``, ``/handlers``, ``/data``, ``/review`` and their ``/api`` reads."""

    def _review_page(self, archive: Archive, version: str | None) -> None:
        """Every proposal for one capture, worst first.

        Building the table parses the whole bundle, so the first request for a
        label is slow and the rest are not: the archive's bundle for a label
        cannot change, so keeping the built table is keeping a fact rather than
        caching a guess.
        """
        context = review_context(archive, version)
        body = _html("review.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rules_page(self, archive: Archive, version: str | None) -> None:
        label = resolve_label(archive, version, Artefact.RULES)
        body = _html(
            "rules.html",
            label=label,
            versions=picker_versions(archive),
            key=colour_key(),
            marks=False,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _handlers_page(self, archive: Archive, version: str | None) -> None:
        """The rule browser's page over the handlers that read the game's tables."""
        exported = self.server.exported_root
        body = _html(
            "rules.html",
            kind="handlers",
            nav_section="/handlers",
            label=handlers_view.handler_label(archive, exported, version) or "",
            versions=handlers_view.handler_versions(archive, exported),
            key=colour_key(),
            marks=False,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _data_page(
        self,
        archive: Archive,
        version: str | None,
        repo: str | None,
        section: str | None = None,
    ) -> None:
        """The data browser, optionally opened on one repository or one section.

        ``section`` is where a table read in a rule lands. It names a section
        rather than a repository because a section is not always one
        repository -- ``Research`` is built into three -- and the page lists
        what it found rather than choosing between them.
        """
        label = resolve_label(archive, version, Artefact.DATA)
        reading = repositories_for_section(archive, label, section)
        body = _html(
            "data.html",
            label=label,
            repo=repo,
            section=section,
            reading_section=reading,
            raw=self._raw_section(label, section) if section and not reading else None,
            versions=picker_versions(archive),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _raw_section(self, label: str, section: str) -> dict[str, Any] | None:
        """A section no repository reads, as the game ships it, for the page to show.

        Rows of values come back as a grid with the column numbers; any other
        shape as indented JSON. At most :data:`RAW_ROWS` rows are drawn.
        """
        asked = self.server.sections_root / label / f"{section}.json"
        if not asked.resolve().is_relative_to(self.server.sections_root.resolve()):
            return None
        if not generated_files.exists(asked):
            return None
        content = json.loads(generated_files.read_bytes(asked))
        if isinstance(content, list) and content and all(isinstance(row, list) for row in content):
            width = max(len(row) for row in content)
            if width > len(content) and width > RAW_WIDE:
                # A few very long rows read better turned: one line per column.
                turned = [
                    [str(row[i]) if i < len(row) else "" for row in content]
                    for i in range(min(width, RAW_ROWS))
                ]
                return {"rows": turned, "width": len(content), "total": width, "turned": True}
            return {
                "rows": [[str(cell) for cell in row] for row in content[:RAW_ROWS]],
                "width": width,
                "total": len(content),
                "turned": False,
            }
        text = json.dumps(content, indent=1, ensure_ascii=False)
        return {"text": text[:RAW_TEXT], "cut": len(text) > RAW_TEXT}

    def _api_rules(self, archive: Archive, label: str) -> None:
        """One capture's rules laid out for the browser: seconds once, so prepared."""

        def make() -> bytes:
            context = rule_browser_context(archive, label)
            return _json({"detailed": context.detailed, "rules": [asdict(r) for r in context.rules]})

        held = archive.by_label(label).path(Artefact.RULES)
        stamp = held.stat().st_mtime if held.is_file() else None
        body = preparing.ready(
            "rules", (str(archive.root), label, stamp), f"Laying out the rules of {label}", make
        )
        self._send(HTTPStatus.OK, "application/json", body)

    def _api_handlers(self, archive: Archive, label: str) -> None:
        """One capture's handlers, or none where they were never written.

        None is an answer and not a 404: the page says which command writes
        them, which is what a reader asking needs.
        """
        try:
            rows = handlers_view.handler_views(archive, self.server.exported_root, label)
        except FileNotFoundError:
            rows = []
        payload = {"detailed": True, "rules": [asdict(one) for one in rows]}
        self._send(HTTPStatus.OK, "application/json", _json(payload))

    def _api_data(self, archive: Archive, label: str) -> None:
        data = archive.by_label(label).data().values
        self._send(HTTPStatus.OK, "application/json", _json(data))

    def _api_data_links(self, archive: Archive, label: str) -> None:
        links = linked_rules_by_repo(archive, label)
        self._send(HTTPStatus.OK, "application/json", _json(links))
