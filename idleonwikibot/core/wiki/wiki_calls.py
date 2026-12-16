"""What every part of the wiki client calls: one API request, made by :class:`~idleonwikibot.core.wiki.client.Wiki`."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from idleonwikibot.core.extract.game_values import Json


class WikiCalls:
    """The request every call of the wiki client goes through."""

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError

    def _listed(self, asked: Mapping[str, str]) -> list[Mapping[str, Json]]:
        """Every row of a ``list=`` query, its continuations followed."""
        raise NotImplementedError
