"""The files the wiki holds, read once: each SHA-1 to its files, and the file redirects.

`wiki_files` reads ``list=allimages`` with each file's SHA-1 and the File: redirects
(read-only) into the picture index's `WikiFiles`. The picture index and the new-art plan
look a game picture up there by its bytes, and a wanted name by its spelling.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.core.wiki.client import Wiki
from idleonwikibot.views.picture_index import WikiFiles


def wiki_files(wiki: Wiki) -> WikiFiles:
    """Every file the wiki holds, with its SHA-1, and its file redirects (read-only)."""
    by_sha1: dict[str, list[str]] = defaultdict(list)
    for name, sha1 in wiki.file_list():
        by_sha1[sha1].append(name)
    return WikiFiles({sha: tuple(sorted(held)) for sha, held in by_sha1.items()}, frozenset(wiki.file_redirects()))
