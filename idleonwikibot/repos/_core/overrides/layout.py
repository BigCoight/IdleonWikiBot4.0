"""Readers of ``layout/``: placeholder names, unpublished repositories, picture groups and scale families."""

from __future__ import annotations

from functools import lru_cache

from idleonwikibot.models.overrides.layout.asset_groups import AssetGroupsFile
from idleonwikibot.models.overrides.layout.changelog_pages import ChangelogPagesFile
from idleonwikibot.models.overrides.layout.placeholders import PlaceholdersFile
from idleonwikibot.models.overrides.layout.scale_families import ScaleFamiliesFile
from idleonwikibot.repos._core.overrides.files import override_file


@lru_cache(maxsize=1)
def placeholder_names() -> frozenset[str]:
    """Names marking a row as padding rather than content."""
    return frozenset(name.strip().lower() for name in override_file(PlaceholdersFile).names)


@lru_cache(maxsize=1)
def unpublished_repositories() -> frozenset[str]:
    """Repositories that get no changelog page, by class name.

    Not a claim that the repository is redundant -- it is exported like any
    other. It says only that everything it holds already reaches a reader
    through another repository's page, so a second page would say the same
    change happened twice.
    """
    return frozenset(override_file(ChangelogPagesFile).excluded)


@lru_cache(maxsize=1)
def asset_groups() -> dict[str, str]:
    """Family prefix (or ``prefix*``) to the folder it belongs in.

    The automatic clustering in `export.image_groups` handles most families; this
    is for the ones it cannot reach. `CardsA` and `2CardsA` are the same kind of
    picture and nothing in either name says so, so no rule that groups them would
    avoid grouping everything else that starts with a digit.

    Raises:
        pydantic.ValidationError: If an entry is missing a field.
        ValueError: If two rules name the same pattern. Two rules for one family means the folder a picture lands in
            depends on file order, which is the kind of answer that is right
            until somebody re-saves the file.
    """
    groups: dict[str, str] = {}
    for entry in override_file(AssetGroupsFile).group:
        for pattern in entry.families:
            if pattern in groups:
                raise ValueError(f"Two asset groups claim {pattern!r}: {groups[pattern]!r} and {entry.name!r}.")
            groups[pattern] = entry.name
    return groups


@lru_cache(maxsize=1)
def scale_families() -> frozenset[str]:
    """Family prefixes that are the game's smaller copy of art it already ships.

    2,244 files say so in their own name by ending ``_x1``. These do not: the
    developer spelled the same idea differently, so ``CardsA0.png`` is the 1x
    copy of ``2CardsA0.png`` and nothing in either filename says so. The whole
    ``Cards*`` half is that: a naming the game is simply inconsistent about.

    Listed as exact prefixes rather than a pattern. A wildcard over ``Cards``
    would take ``CardsBorder`` and ``CardsBlank`` with it, and pictures missing
    from the export look exactly like pictures the game does not ship.

    Raises:
        ValueError: If an entry has no prefix. A half-written entry would drop
            nothing and read as though it had.
    """
    prefixes: set[str] = set()
    for entry in override_file(ScaleFamiliesFile).family:
        if not entry.prefix:
            raise ValueError(f"A scale-family entry has no prefix: {entry}")
        prefixes.add(entry.prefix)
    return frozenset(prefixes)


def is_placeholder(key: str) -> bool:
    """Whether a key names a placeholder row.

    Placeholders stay in the ordered export -- the game indexes into these arrays,
    so positions matter -- but are kept out of the keyed export, where they are
    noise and where several rows named "FILLER" would collide.
    """
    return key.strip().lower() in placeholder_names()
