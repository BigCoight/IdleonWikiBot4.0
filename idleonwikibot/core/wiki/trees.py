"""Where each kind of wiki page is written, and how its pages are named.

The export writes more than one kind of page and they go to the wiki under
different naming schemes. An entity page is its own title -- ``Amarok.txt``
uploads to `Amarok` -- while a changelog page is
``Changelog/<version>/<Name>``, and the file it sits in is named after the
repository rather than after the page.

**Which tree a file came out of is what decides its title**, so the tree is
passed around as a value rather than worked out from the path. A caller that
has to look at a directory's name to decide what is in it can only ever say
what it is *not*, and a repository whose name happened to match the convention
would change what the uploader did without anything saying so.

One directory per kind, and a directory exists because something wrote it.
There is no reserved empty directory: an empty tree that is always present is a
claim that something writes it.
"""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path

from idleonwikibot.core.wiki import changes

#: The export subdirectory holding every kind of page, under one version's
#: export root. Written here rather than spelled at each call site, so the
#: three trees below and the root they sit in are named in one place.
WIKITEXT = "wikitext"


class Tree(StrEnum):
    """One kind of page, and the directory the export writes it under."""

    #: One directory per repository, one file per entity, named by page title.
    REPO = "repo"
    #: ``<Category>/<Repo>.txt``, the shape the reference export uses and the
    #: shape `wiki-diff` compares against.
    CHANGES = "changes"


def root_of(version_root: Path) -> Path:
    """The directory every tree sits under, inside one version's export.

    Args:
        version_root: One version's export directory --
            ``<exported root>/<version>`` -- which is what every caller holds.
    """
    return version_root / WIKITEXT


def folder_of(version_root: Path, tree: Tree) -> Path:
    """One tree's own directory, inside one version's export."""
    return root_of(version_root) / tree.value


def title_of(tree: Tree, path: Path, version: str) -> str:
    """The wiki title one written file goes to.

    Args:
        tree: Which tree the file was found in. This is the whole reason the
            argument exists -- the two trees name their pages differently, and
            the file alone cannot say which scheme it belongs to.
        path: The written file. Its stem is the page title in
            :attr:`Tree.REPO` and the repository's class name in
            :attr:`Tree.CHANGES`.
        version: The build the pages were written from, which a changelog
            page's title contains and an entity page's does not.
    """
    if tree is Tree.CHANGES:
        return changes.page_title(version, path.stem)
    return path.stem
