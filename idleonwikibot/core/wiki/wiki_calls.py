"""What every part of the wiki client calls: one API request, made by :class:`~idleonwikibot.core.wiki.client.Wiki`."""

from __future__ import annotations

from typing import Any


class WikiCalls:
    """The request every call of the wiki client goes through."""

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError
