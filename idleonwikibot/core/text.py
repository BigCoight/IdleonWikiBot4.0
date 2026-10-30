"""The bot's own string helpers: names the code makes, not the game's text.

Game text goes through :class:`idleonwikibot.models._core.types.GameText` and
:func:`~idleonwikibot.models._core.types.spaced`; nothing here reads the game.
"""

from __future__ import annotations

import re
from collections.abc import Sequence


def snake(name: str) -> str:
    """``GuildBonus`` as the module or table name the tree uses: ``guild_bonus``."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def file_stem(identifier: str) -> str:
    """``assets/data/Ccards27.png`` -> ``Ccards27``: the file's name without folder or suffix."""
    return identifier.rsplit("/", 1)[-1].rsplit(".", 1)[0]


def nth[T](values: Sequence[T], index: int) -> T | None:
    """``values[index]``, or ``None`` past the end."""
    return values[index] if index < len(values) else None
