"""The app's capture and labelling: drawing a fact's code, labelling a section, and recording a decision."""

from __future__ import annotations

import json
from http import HTTPStatus

from idleonwikibot import paths
from idleonwikibot.core.app import (
    capture_view,
    fact_code_view,
    facts_view,
    jobs,
    labelling_view,
    preparing,
    runner,
)
from idleonwikibot.core.app.render import html as _html
from idleonwikibot.core.app.render import json_bytes as _json
from idleonwikibot.core.app.render import text as _text
from idleonwikibot.core.app.views.common import picker_versions, resolve_label
from idleonwikibot.core.app.views.review import record_decision
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.core.store.entry import Artefact


class CaptureRoutes(WorkRoutes):
    """``/capture``, ``/facts``, ``/label`` and their POSTs."""

    def _label_page(
        self,
        archive: Archive,
        version: str | None,
        section: str | None,
        repo: str | None,
    ) -> None:
        """The labelling screen on one section or repository, or the list of sections."""
        label = resolve_label(archive, version, Artefact.DATA)
        versions = picker_versions(archive)
        roots = self.server.roots
        if not section and not repo:
            body = _html(
                "label_list.html",
                label=label,
                versions=versions,
                sections=labelling_view.section_rows(roots, label),
            )
        else:
            body = _html(
                "label.html",
                label=label,
                versions=versions,
                context=labelling_view.page_context(roots, label, section, repo),
            )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _capture_page(self, archive: Archive, query: dict[str, str]) -> None:
        """A body drawn to click, from a rule, a handler or a string it holds."""
        context = capture_view.page_context(archive, query) if query else {
            "label": "", "query": {}, "error": None, "found": []}
        body = _html("capture.html", context=context, systems=capture_view.systems(paths.REPO_ROOT))
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _fact_code_page(self, archive: Archive, query: dict[str, str]) -> None:
        """One fact drawn on the code it reads, on one build."""
        context = fact_code_view.page_context(archive, query, self.server.history_root)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", _html("fact_code.html", context=context))

    def _facts_page(self, fact: str | None) -> None:
        """Every fact's history over the archived builds, or one fact's."""
        detail = facts_view.detail(fact, self.server.history_root) if fact else None
        body = _html("facts.html", rows=facts_view.rows(self.server.history_root), detail=detail)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _label(self, path: str, body: str) -> None:
        """Preview or save the labels a labelling page posted, as JSON.

        A refusal -- labels with problems, a file in the way -- is an answer,
        not an error: it comes back with every reason, for the page to show.
        """
        try:
            payload = json.loads(body)
            roots = self.server.roots
            if path == "/label/rows":
                answer = labelling_view.rows_payload(roots, payload)
            elif path == "/label/preview":
                answer = labelling_view.preview_payload(roots, payload)
            else:
                answer = labelling_view.save_payload(roots, payload)
                check = answer.pop("check", None)
                if check is not None:
                    job = self.server.jobs.submit("label check", check, runner.display(check))
                    answer["job"] = job.summary()
        except preparing.Preparing as pending:
            self._send(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain; charset=utf-8",
                       _text(f"Still preparing: {pending.what}. Try again in a moment."))
            return
        except (KeyError, ValueError, jobs.Refused) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))

    def _capture(self, path: str, body: str) -> None:
        """Offer shapes for a selection, or save one, as JSON.

        A save writes the declaration and its test into this checkout; a
        refusal comes back with its reasons and writes nothing.
        """
        try:
            payload = json.loads(body)
            archive = self.server.archive
            if path == "/capture/offer":
                answer = capture_view.offer_payload(archive, payload)
            else:
                answer = capture_view.save_payload(archive, payload, paths.REPO_ROOT)
        except preparing.Preparing as pending:
            self._send(HTTPStatus.SERVICE_UNAVAILABLE, "text/plain; charset=utf-8",
                       _text(f"Still preparing: {pending.what}. Try again in a moment."))
            return
        except (KeyError, ValueError, FileNotFoundError, MissingArtefact) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))

    def _decide(self, values: dict[str, str]) -> None:
        """Confirm or reject **one** proposal.

        One key per request, and there is no shape of request that carries
        several. That is the "no bulk accept" rule as an absent code path rather
        than a remembered check: a page cannot grow a button the server will not
        answer.

        No typed confirmation: typing a label back is an act about *a whole
        capture*, and what is being asked here
        is already an act about one named thing with its evidence beside it. It
        writes one entry into a file under `overrides/`, which is in git and has
        a second copy; nothing here reaches `archive/`.
        """
        from idleonwikibot.core.naming.store import NotStorable

        try:
            written = record_decision(
                self.server.archive,
                values.get("version") or None,
                values.get("subject", ""),
                values.get("key", ""),
                values.get("verdict", ""),
            )
        except (KeyError, ValueError, NotStorable, MissingArtefact) as error:
            self._send(
                HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error)
            )
            return
        self._send(HTTPStatus.OK, "text/plain; charset=utf-8", _text(written))
