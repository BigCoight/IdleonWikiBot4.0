"""Where each override file lives, and reading one: ``FOLDER_OF``, ``path_of``, ``load``, and the verdict words the evidenced files share."""

from __future__ import annotations

import tomllib
from functools import cache
from pathlib import Path
from typing import Any

from idleonwikibot import paths

OVERRIDES_DIR = paths.OVERRIDES_DIR


#: Stems held as a directory of files, one per container or section, rather than
#: as a single file. Both are large enough that a regeneration rewriting the
#: whole thing puts five hand-worked entries at risk.
SPLIT_STEMS = frozenset({"save_indexes", "section_indexes"})


def folders_under(root: Path) -> dict[str, str]:
    """Each stem's folder under ``root``: where its file (or, for a split stem, its directory) is.

    Raises:
        ValueError: If two folders hold a file of the same stem: the folders mean different
            things (an entry in ``names/`` needs evidence, one in ``layout/`` does not), so a
            stem in two of them is a file nobody has decided about.
    """
    found: dict[str, str] = {}
    for folder in sorted(one for one in root.iterdir() if one.is_dir() and not one.name.startswith(("_", "."))):
        held = [one.stem for one in folder.glob("*.toml")] + [one.name for one in folder.iterdir() if one.name in SPLIT_STEMS]
        for stem in held:
            if stem in found:
                raise ValueError(f"overrides: {stem} is in both {found[stem]}/ and {folder.name}/")
            found[stem] = folder.name
    return found


#: Which folder under ``overrides/`` holds each file, by stem: the folder its file is in. A reader
#: passes a stem and never a path, so a file moves between folders by moving it, and nowhere else.
#: A stem no folder holds is refused rather than guessed at.
FOLDER_OF: dict[str, str] = folders_under(OVERRIDES_DIR)




#: A name that has been checked by a person and may be printed in the
#: deciphered logic. Anything else is written down and shown in the report only.
CONFIRMED = "confirmed"


#: A name that has evidence behind it and nobody's word for it yet.
PROPOSED = "proposed"


#: A name a person looked at and turned down. It keeps the name that was
#: rejected, which is the whole point: without it every regeneration re-proposes
#: what was already declined and the review queue only ever grows.
REJECTED = "rejected"


#: Written where a person has established that no route reaches the thing at
#: all. Rare by hand -- the derived table works this out every run -- and
#: accepted here so somebody who has done the looking can say so.
UNREACHABLE = "unreachable"


#: Every verdict an entry may carry. A name is printed in the logic only when it
#: is CONFIRMED, and offered behind `--with-proposals` only when it is PROPOSED:
#: a rejected name reaching a page under a `?` would be the queue growing back.
VERDICTS = (CONFIRMED, PROPOSED, REJECTED, UNREACHABLE)


#: Every route a save-slot name may come from. **Never blended**: a name
#: transcribed from another project is a different kind of claim from one read
#: off the game's own code, and a reader has to be able to tell which they have.
#:
#: Written down once because a route arriving is a decision, not an
#: implementation detail. A source outside this list is refused when the atlas is
#: loaded, which is loud; one quietly accepted would put a claim of an unstated
#: kind into a file people act on.
SOURCES = (
    #: The game's own code puts something named into the slot.
    "write",
    #: Transcribed from a project that reads real cloud saves.
    "idleon-efficiency",
    #: The game reads this slot and a shipped table's row at the same index in
    #: one expression, so the container is indexed by that table's rows.
    "paired index",
    #: The game's author said so. None yet.
    "developer",
    #: A rule of the game reads the slot as the count its value grows with (opals
    #: bought, layers cleared): the rule and the expression that reads it, quoted.
    "rule",
)


def path_of(name: str) -> Path:
    """Where the override file or directory with this stem lives.

    Args:
        name: File stem, e.g. ``"placeholders"``.

    Raises:
        KeyError: If no folder holds a file of this stem. A new override file is
            put in the folder whose kind of claim it makes.
    """
    folder = FOLDER_OF[name]
    if name in SPLIT_STEMS:
        return OVERRIDES_DIR / folder / name
    return OVERRIDES_DIR / folder / f"{name}.toml"


@cache
def load(name: str) -> dict[str, Any]:
    """Read one override file, or one directory of them as if it were a file.

    A split stem's files are read in sorted order and their lists joined, so a
    caller sees the same single list it saw when they were one file. Keys that
    are not lists are taken from whichever file holds them, and two files
    holding the same non-list key is an error rather than a precedence rule --
    nothing in these directories is shaped that way, and inventing a winner
    would hide the day one is.

    Args:
        name: File stem under ``overrides/``, e.g. ``"placeholders"``.

    Raises:
        FileNotFoundError: If the file or directory is absent. These are part of
            the source tree, so a missing one is a broken checkout rather than a
            soft condition to work around.
        KeyError: If the stem is not declared in :data:`FOLDER_OF`.
        ValueError: If two files of a split stem hold the same non-list key.
    """
    path = path_of(name)
    if name in SPLIT_STEMS:
        return _load_directory(name, path)
    if not path.is_file():
        raise FileNotFoundError(f"No override file at {path}")
    with path.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    return data


def _load_directory(name: str, path: Path) -> dict[str, Any]:
    """Every ``.toml`` in one split stem's directory, joined into one mapping."""
    if not path.is_dir():
        raise FileNotFoundError(f"No override directory at {path}")
    joined: dict[str, Any] = {}
    seen: dict[str, Path] = {}
    for part in sorted(path.glob("*.toml")):
        with part.open("rb") as handle:
            data = tomllib.load(handle)
        for key, value in data.items():
            if isinstance(value, list):
                joined.setdefault(key, []).extend(value)
                continue
            if key in seen:
                raise ValueError(
                    f"{name}: `{key}` is given in both {seen[key].name} and "
                    f"{part.name}, and neither wins"
                )
            seen[key] = part
            joined[key] = value
    return joined
