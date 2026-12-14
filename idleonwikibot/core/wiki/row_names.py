"""The wiki's names for rows the game names nowhere (the reef's corals), by their place.

``overrides/wiki/bonus_systems.toml`` holds them under ``[names]``, one list per
repository in the rows' order; a bonus list and the system's own page read the same.
Rows of one stat that share a name are told apart by their key, or by their own text
where the system's entry says ``apart_by_text`` (:func:`told_apart`).
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Sequence
from typing import Protocol

from idleonwikibot.models._core.types import spaced
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.repos._core.overrides.files import override_file


def row_names(repository: str) -> tuple[str, ...]:
    """The wiki's names for ``repository``'s rows, by place from 0; none where the game names them."""
    return tuple(override_file(BonusSystemsFile).names.get(repository, ()))


def row_name(repository: str, place: int | None) -> str:
    """The wiki's name for the row at ``place``, or "" where it has none."""
    names = row_names(repository)
    return names[place] if place is not None and 0 <= place < len(names) else ""


class Told(Protocol):
    """A bonus as :func:`told_apart` reads it: its repository, its key and its own text."""

    @property
    def repository(self) -> str: ...
    @property
    def key(self) -> str: ...
    @property
    def text(self) -> str: ...


def own_words(text: str) -> str:
    """A row's own text as words, its marks left out: ``+{% Mining Efficiency`` reads ``+% Mining Efficiency``."""
    return " ".join(re.sub(r"[{}$~^#]", "", spaced(text)).split())


def told_apart[T: Told](group: Sequence[T]) -> dict[T, str]:
    """What tells each of ``group`` apart where their names are shared: its own words where its
    system's entry says ``apart_by_text`` and no other of the group has the same, else its key."""
    by_text = {one.repository for one in override_file(BonusSystemsFile).system if one.apart_by_text}
    own = {one: own_words(one.text) if one.repository in by_text else "" for one in group}
    counted = Counter(own.values())
    return {one: own[one] if own[one] and counted[own[one]] == 1 else one.key for one in group}
