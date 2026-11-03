"""The files the wiki holds, read once: each SHA-1 to its files, and the file redirects.

``WikiFiles.from_wiki`` reads ``list=allimages`` with each file's SHA-1 and the File:
redirects (read-only). The picture index and the new-art plan look a game picture up
here by its bytes, and a wanted name by its spelling.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field

from idleonwikibot.core.wiki.client import Wiki


def loose(name: str) -> str:
    """A file name with case and everything but letters and digits dropped."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


@dataclass
class WikiFiles:
    """The files the wiki holds: each SHA-1 to the files holding those bytes, and file redirects."""

    by_sha1: dict[str, tuple[str, ...]]
    redirects: frozenset[str] = frozenset()
    names: frozenset[str] = field(init=False)
    _loose: dict[str, list[str]] = field(init=False, repr=False)
    _sha1: dict[str, str] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self.names = frozenset(name for held in self.by_sha1.values() for name in held) | self.redirects
        found: dict[str, list[str]] = defaultdict(list)
        for name in self.names:
            found[loose(name)].append(name)
        self._loose = dict(found)
        self._sha1 = {name: sha for sha, held in self.by_sha1.items() for name in held}

    @classmethod
    def from_wiki(cls, wiki: Wiki) -> WikiFiles:
        """Every file the wiki holds, with its SHA-1, and its file redirects (read-only)."""
        by_sha1: dict[str, list[str]] = defaultdict(list)
        for name, sha1 in wiki.file_list():
            by_sha1[sha1].append(name)
        return cls({sha: tuple(sorted(held)) for sha, held in by_sha1.items()}, frozenset(wiki.file_redirects()))

    def held(self, name: str) -> str:
        """The file ``name`` stands for on the wiki, or ``""``: itself, or the one
        file it differs from only in case or punctuation."""
        if name in self.names:
            return name
        matched = self._loose.get(loose(name), [])
        return matched[0] if len(matched) == 1 else ""

    def sha1_of(self, name: str) -> str:
        """The SHA-1 of a wiki file, or ``""`` for a redirect or a file whose bytes are unknown."""
        return self._sha1.get(name, "")

    def with_bytes(self, sha1: str) -> tuple[str, ...]:
        """The wiki files holding these bytes, by name."""
        return self.by_sha1.get(sha1, ())
