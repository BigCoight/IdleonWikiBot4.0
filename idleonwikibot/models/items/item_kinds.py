"""Items of one model among every item, typed."""

from __future__ import annotations

from collections.abc import Iterable

from idleonwikibot.models.items.base_item import BaseItem


def of_kind[T: BaseItem](items: Iterable[BaseItem | None], kind: type[T]) -> list[T]:
    """The items that are ``kind`` (an upgrade stone, a weapon), in order; a missing item is none."""
    return [one for one in items if isinstance(one, kind)]
