"""The app's changelog pages: two builds compared, one page of the comparison, and the pictures it shows."""

from __future__ import annotations

import mimetypes
from http import HTTPStatus

from idleonwikibot.core.app.render import html as _html
from idleonwikibot.core.app.views.asset_previews import image_cache
from idleonwikibot.core.app.views.changelog import (
    changelog_context,
    changelog_page_context,
    colour_key,
)
from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.app.views.rederiving import NeedsRederiving
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.diff import pictures
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.images import picture_bytes


class ChangelogRoutes(WorkRoutes):
    """``/changelog``, ``/blob`` and ``/diff``."""

    def _changelog(self, archive: Archive, old: str | None, new: str | None) -> None:
        held = len(picker_versions(archive))
        if held < 2:
            # Not made yet rather than not found: the next capture makes it.
            raise FileNotFoundError(
                f"The archive holds {held} capture(s) and a changelog compares two."
            )
        try:
            context = changelog_context(archive, old, new)
        except NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html("changelog.html", context=context)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _rederiving(self, pending: NeedsRederiving) -> None:
        """The page that builds the comparison you asked for, and shows the wait.

        It does not run the pipeline itself. It renders, and its own script
        posts the real `changelog` command to `/run` -- the one route into the
        pipeline, which holds the single-run lock and records what it ran -- then
        loads the comparison once that exits. So a page view cannot start a
        rebuild that an `update` is unaware of, and what the app runs stays what
        you would have typed.
        """
        body = _html("rederiving.html", pending=pending.pending)
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _changelog_page(
        self, archive: Archive, old: str | None, new: str | None, kind: str, slug: str
    ) -> None:
        """One repository's or one function's page of a patch.

        The pair travels in the query string exactly as it does on the index, so
        a link out of one page keeps the comparison it belongs to. A page for a
        pair that has none is a 404 through the `KeyError` the route already
        catches -- a page exists when something changed, so asking for one that
        does not is asking about something this patch did not touch.
        """
        try:
            context = changelog_page_context(archive, old, new, kind, slug)
        except NeedsRederiving as pending:
            self._rederiving(pending)
            return
        body = _html(
            "changelog_page.html",
            context=context,
            key=colour_key(),
            marks=True,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _blob(self, archive: Archive, filename: str) -> None:
        """One stored image, as a picture rather than as the pak stored it.

        The pak keeps its contents compressed, so a blob read straight off disk
        is a gzip stream under a `.png` name -- all 16,232 of them, which is
        why a preview reading one directly renders nothing. `picture_bytes`
        unpacks and caches, so the second request for the same image is a file
        read.
        """
        digest, _, suffix = filename.partition(".")
        try:
            data = picture_bytes(
                archive, image_cache(), digest, f".{suffix}" if suffix else ""
            )
        except (FileNotFoundError, ValueError, NotAnImage):
            self._send(HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"No such blob.")
            return
        content_type = mimetypes.guess_type(filename)[0] or "application/octet-stream"
        self._send(HTTPStatus.OK, content_type, data)

    def _picture_diff(self, archive: Archive, old: str, filename: str) -> None:
        """The third pane for one redrawn picture: where its pixels changed.

        Computed rather than stored, so it cannot be a blob. A route rather
        than a `data:` URI in the page: eighteen pictures inside one document
        is about 1.5 MB of base64 that no browser can cache, built again on
        every page load.

        A pair of different sizes 409s rather than 404s. There is nothing
        missing -- both pictures are here -- and what cannot be done is laying
        one over the other; the page says so in words and never asks for this,
        so reaching it at all means somebody typed the URL.
        """
        new, _, suffix = filename.partition(".")
        suffix = f".{suffix}" if suffix else ""
        try:
            cache = image_cache()
            data = pictures.render(
                picture_bytes(archive, cache, old, suffix),
                picture_bytes(archive, cache, new, suffix),
            )
        except (FileNotFoundError, ValueError, NotAnImage, OSError) as error:
            if isinstance(error, pictures.Unalignable):
                self._send(
                    HTTPStatus.CONFLICT,
                    "text/plain; charset=utf-8",
                    str(error).encode("utf-8"),
                )
                return
            self._send(
                HTTPStatus.NOT_FOUND, "text/plain; charset=utf-8", b"No such pair."
            )
            return
        self._send(HTTPStatus.OK, "image/png", data)
