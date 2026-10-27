"""The app's front page and update day: the report, the checklist, what is not yet read, and starting an update."""

from __future__ import annotations

import json
from http import HTTPStatus
from typing import Any

from idleonwikibot.core.app import build_status, coverage_view, update_view
from idleonwikibot.core.app.render import html as _html
from idleonwikibot.core.app.render import json_bytes as _json
from idleonwikibot.core.app.render import text as _text
from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.app.views.versions import releases
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.store import update_checklist
from idleonwikibot.core.store.archive import Archive


class UpdateRoutes(WorkRoutes):
    """``/``, ``/report``, ``/update-checklist``, ``/not-yet-read`` and the update POST."""

    def _index(self, archive: Archive) -> None:
        """The update page while an update is due or half done; the captures otherwise.

        Due: a game is installed and its build is not captured. Half done: the
        newest build with a report has a publish step not ticked.
        """
        status = build_status.check(archive)
        page = coverage_view.report_page(archive, self.server.exported_root, None)
        if page.label is not None:
            update = self._update(page.label)
            if (status.found and not status.up_to_date) or update.publishing_left:
                self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                           _html("report.html", page=page, update=update, status=status,
                                 wiki=update_view.page_url()))
                return
        body = _html(
            "index.html",
            status=status,
            releases=releases(archive),
            total=len(picker_versions(archive)),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _report_page(self, archive: Archive, version: str | None) -> None:
        """What the last update of a build found: what broke, what is new, what changed."""
        page = coverage_view.report_page(archive, self.server.exported_root, version)
        update = self._update(page.label) if page.label else None
        self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                   _html("report.html", page=page, update=update, status=None,
                         wiki=update_view.page_url()))

    def _update_checklist_page(self, archive: Archive, version: str | None) -> None:
        """The checklist ``update-checklist`` wrote for a build, as it wrote it."""
        label = version or coverage_view.report_page(archive, self.server.exported_root, None).label or ""
        path = self.server.repo_root / ".claude" / "context" / "updates" / f"{label}-checklist.md"
        text = path.read_text(encoding="utf-8") if label and path.is_file() else ""
        self._send(HTTPStatus.OK, "text/html; charset=utf-8",
                   _html("update_checklist.html", label=label, text=text, path=path.as_posix()))

    def _update(self, label: str) -> update_view.UpdatePage:
        return update_view.page(label, self.server.exported_root, self.server.repo_root, self.server.updates_root)

    def _not_yet_read_page(
        self, archive: Archive, which: str, version: str | None, new_only: bool
    ) -> None:
        """One of the two "Not yet read" lists, optionally only what is new."""
        page = coverage_view.lists_page(archive, self.server.exported_root, version, new_only)
        body = _html(f"not_yet_read_{which}.html", page=page)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _update_post(self, path: str, body: str) -> None:
        """Tick a stored checklist step by hand, or file a question; JSON either way.

        Measured steps are not ticked by hand: what they measure is the answer.
        """
        try:
            payload = json.loads(body)
            if not isinstance(payload, dict) or not payload:
                raise ValueError("an empty request does nothing here")
            if path == "/questions/add":
                answer: dict[str, Any] = {"filed": update_view.file_question(payload)}
            else:
                step = str(payload.get("step", ""))
                if step not in update_checklist.KEYS or any(
                    one.key == step and one.measured for one in update_checklist.STEPS
                ):
                    raise ValueError(f"{step!r} is not a step ticked by hand")
                label = str(payload.get("label", ""))
                self.server.archive.by_label(label)
                held = update_checklist.mark(label, step, payload.get("done") is True, self.server.updates_root)
                answer = {"ticked": held.ticked}
        except (KeyError, ValueError) as error:
            self._send(HTTPStatus.BAD_REQUEST, "text/plain; charset=utf-8", _text(error))
            return
        self._send(HTTPStatus.OK, "application/json", _json(answer))
