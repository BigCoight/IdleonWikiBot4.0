"""Readers of ``layout/``: placeholder names, unpublished repositories, picture groups and scale families."""

from __future__ import annotations

from functools import lru_cache

from idleonwikibot.repos._core.overrides.loader import load


@lru_cache(maxsize=1)
def placeholder_names() -> frozenset[str]:
    """Names marking a row as padding rather than content."""
    names = load("placeholders").get("names", [])
    return frozenset(str(name).strip().lower() for name in names)


@lru_cache(maxsize=1)
def unpublished_repositories() -> frozenset[str]:
    """Repositories that get no changelog page, by class name.

    Not a claim that the repository is redundant -- it is exported like any
    other. It says only that everything it holds already reaches a reader
    through another repository's page, so a second page would say the same
    change happened twice.
    """
    excluded = load("changelog_pages").get("excluded", [])
    return frozenset(str(name) for name in excluded)


@lru_cache(maxsize=1)
def asset_groups() -> dict[str, str]:
    """Family prefix (or ``prefix*``) to the folder it belongs in.

    The automatic clustering in `export.image_groups` handles most families; this
    is for the ones it cannot reach. `CardsA` and `2CardsA` are the same kind of
    picture and nothing in either name says so, so no rule that groups them would
    avoid grouping everything else that starts with a digit.

    Raises:
        ValueError: If an entry is missing a field, or two rules name the same
            pattern. Two rules for one family means the folder a picture lands in
            depends on file order, which is the kind of answer that is right
            until somebody re-saves the file.
    """
    groups: dict[str, str] = {}
    for entry in load("asset_groups").get("group", []):
        try:
            name, families = str(entry["name"]), entry["families"]
        except KeyError as missing:
            raise ValueError(f"An asset group has no {missing} field: {entry}") from None
        for pattern in families:
            if str(pattern) in groups:
                raise ValueError(
                    f"Two asset groups claim {pattern!r}: "
                    f"{groups[str(pattern)]!r} and {name!r}."
                )
            groups[str(pattern)] = name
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
    for entry in load("scale_families").get("family", []):
        prefix = str(entry.get("prefix", ""))
        if not prefix:
            raise ValueError(f"A scale-family entry has no prefix: {entry}")
        prefixes.add(prefix)
    return frozenset(prefixes)


def is_placeholder(key: str) -> bool:
    """Whether a key names a placeholder row.

    Placeholders stay in the ordered export -- the game indexes into these arrays,
    so positions matter -- but are kept out of the keyed export, where they are
    noise and where several rows named "FILLER" would collide.
    """
    return key.strip().lower() in placeholder_names()
