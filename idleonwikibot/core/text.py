"""The bot's own string helpers: names the code makes, and names found in text handed in.

Game text goes through :class:`idleonwikibot.models._core.types.GameText` and
:func:`~idleonwikibot.models._core.types.spaced`; nothing here reads the game.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence


def snake(name: str) -> str:
    """``GuildBonus`` as the module or table name the tree uses: ``guild_bonus``."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def file_stem(identifier: str) -> str:
    """``assets/data/Ccards27.png`` -> ``Ccards27``: the file's name without folder or suffix."""
    return identifier.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def nth[T](values: Sequence[T], index: int) -> T | None:
    """``values[index]``, or ``None`` past the end."""
    return values[index] if index < len(values) else None


def distinct[T](values: Iterable[T]) -> list[T]:
    """``values`` without repeats, each where it first comes."""
    seen: set[T] = set()
    out: list[T] = []
    for one in values:
        if one not in seen:
            seen.add(one)
            out.append(one)
    return out


def mention(texts: Sequence[str], name: str) -> tuple[int, str] | None:
    """The first of ``texts`` that names ``name``, and how it words it: its position, and as
    many of its words as ``name`` has from where ``name``'s first word stands (``Jelly
    Operator`` in "Boosts your Jelly Operator Bloodcell gain" for ``Jelly Operation``).
    ``None`` where none names it.
    """
    first, count = name.split()[0], len(name.split())
    for at, text in enumerate(texts):
        words = [word.strip(".,!?'") for word in text.split()]
        if first in words:
            start = words.index(first)
            return at, " ".join(words[start:start + count])
    return None


def words(name: str) -> str:
    """``HatRack`` as words: ``Hat Rack`` (``gamingPC`` ``gaming PC``, ``LAB`` ``LAB``, ``Research_Desk`` ``Research Desk``)."""
    return " ".join(re.split(r"_+|\s+|(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", name)).strip()
