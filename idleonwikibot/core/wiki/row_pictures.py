"""The wiki's picture for one row of a repository, from rules already kept.

Any page that lists game rows (a changelog, a bonus list) asks here. A row's
picture is, in order:

1. its system's rule in ``overrides/wiki/bonus_systems.toml``: ``icon = "item"``
   draws the row as the item it names (``{{ItemDisplay}}``); ``picture`` names its
   file (``Royal Armory Upgrade {#n}.png``), filled from the row by
   :func:`subjects.bonuses.picture_name`;
2. the row's own name as a file (``Power Statue.png``, ``Roll Da Dice.png``).

**Only a file the wiki holds is named**, so a page never draws a broken file
link: a name matches a file exactly, or the one file it differs from only in
case or punctuation (``A PAIR OF GEMS`` is ``A Pair of Gems.png``). A row with no
picture on the wiki gets none; uploading it is a separate step (``wiki-files``).

The files the wiki holds come from the wiki's own file list
(:meth:`Pictures.from_wiki`, read-only) or, offline, from the list
``bonus_pictures.toml`` records (:meth:`Pictures.recorded`).
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.wiki.bonus_pictures import loose, wiki_files
from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.subjects.bonuses import bonus_systems, picture_name, wiki_pictures

#: The extensions a row's own name is tried with, in order.
EXTENSIONS = (".png", ".gif")


@dataclass(frozen=True)
class RowPicture:
    """A row's picture: a file the wiki holds, or an item drawn by ``{{ItemDisplay}}``."""

    file: str = ""
    item: str = ""

    def __bool__(self) -> bool:
        return bool(self.file or self.item)


@dataclass
class Pictures:
    """The files the wiki holds, and each row's picture among them."""

    files: frozenset[str]
    _loose: dict[str, list[str]] = field(default_factory=dict, repr=False)

    def __post_init__(self) -> None:
        found: dict[str, list[str]] = defaultdict(list)
        for name in self.files:
            found[loose(name)].append(name)
        self._loose = dict(found)

    @classmethod
    def from_wiki(cls, wiki: Wiki) -> Pictures:
        """Every file the wiki holds, read from its file list."""
        return cls(frozenset(wiki_files(wiki)))

    @classmethod
    def recorded(cls) -> Pictures:
        """The bonus pictures ``bonus_pictures.toml`` records, without asking the wiki."""
        return cls(wiki_pictures())

    def held(self, name: str) -> str:
        """The file ``name`` stands for on the wiki, or ``""``: itself, or the one
        file it differs from only in case or punctuation."""
        if name in self.files:
            return name
        matched = self._loose.get(loose(name), [])
        return matched[0] if len(matched) == 1 else ""

    def of(self, repository: str, row: Any, place: int, name: str) -> RowPicture:
        """One row's picture.

        Args:
            repository: The row's repository, by class name.
            row: The row as its repository exports it.
            place: Its position in the repository, from 0 (``{#i}``, ``{#n}``).
            name: The name the row is shown by.
        """
        system = bonus_systems()[0].get(repository)
        if system is not None and system.icon == "item" and name:
            return RowPicture(item=name)
        if system is not None and system.picture and isinstance(row, dict):
            held = self.held(picture_name(system, row, place))
            if held:
                return RowPicture(file=held)
        for extension in EXTENSIONS:
            held = self.held(f"{name}{extension}") if name else ""
            if held:
                return RowPicture(file=held)
        return RowPicture()
