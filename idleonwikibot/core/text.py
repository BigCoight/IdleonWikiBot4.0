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


#: Characters a Windows file name may not hold.
FILE_UNSAFE = re.compile(r'[<>:"/\\|?*]')


def file_named(name: str) -> str:
    """``name`` as a file stem: each character Windows refuses in a file name made ``_``, ends trimmed."""
    return FILE_UNSAFE.sub("_", name).strip(" .")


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


#: The mark the game ends a line with where the next line carries the text on, and starts that
#: line with.
ELLIPSIS = "..."
#: Words a line ends on only mid-sentence: the next line carries the sentence on.
CARRIES_ON = frozenset({"a", "an", "the", "your", "to", "of", "for", "and", "or", "with", "in", "on", "at",
                        "by", "from"})


def continued(first: str, second: str) -> str:
    """Two lines the game splits one text over (``...`` ending the first and starting the second)
    as one text: a space between them where the first breaks mid-sentence, on a word that carries
    on, and a full stop where it ends one."""
    head, tail = first.removesuffix(ELLIPSIS).rstrip(), second.removeprefix(ELLIPSIS).lstrip()
    last = head.rsplit(" ", 1)[-1].lower()
    return f"{head} {tail}" if last in CARRIES_ON or head.endswith((".", "!", "?")) else f"{head}. {tail}"
