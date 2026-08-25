"""Hand-maintained data that the game does not supply.

3.0 kept this kind of thing in a Python class (``helpers/Constants.py``) mixed in
with real logic, so correcting a name meant editing code. Here it lives in TOML
under ``overrides/``, editable by anyone maintaining the wiki without touching
Python.

Four files so far: the placeholder list, the asset-family bindings, the item
tables the item definitions index into without ever naming, and the confirmed
verdicts on which ``save.`` attributes are real save state. ``Constants``'s
remaining tables -- ignored enemies, name conflicts, island and post-office names
-- move here as the repositories that need them are ported.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from functools import cache, lru_cache
from pathlib import Path
from typing import Any

OVERRIDES_DIR = Path(__file__).resolve().parent.parent / "overrides"


@cache
def load(name: str) -> dict[str, Any]:
    """Read one override file.

    Args:
        name: File stem under ``overrides/``, e.g. ``"placeholders"``.

    Raises:
        FileNotFoundError: If the file is absent. These are part of the source
            tree, so a missing one is a broken checkout rather than a soft
            condition to work around.
    """
    path = OVERRIDES_DIR / f"{name}.toml"
    if not path.is_file():
        raise FileNotFoundError(f"No override file at {path}")
    with path.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    return data


@lru_cache(maxsize=1)
def placeholder_names() -> frozenset[str]:
    """Names marking a row as padding rather than content."""
    names = load("placeholders").get("names", [])
    return frozenset(str(name).strip().lower() for name in names)


@dataclass(frozen=True, slots=True)
class FamilyBinding:
    """Which table an asset family's trailing number counts through.

    ``SumUpgIc7.png`` is the eighth summoning upgrade's icon, so the family
    ``SumUpgIc`` binds to ``SummonUpgradeRepo`` at offset 0. Every binding
    carries the evidence it rests on, because the alternative -- a plausible
    guess indistinguishable from a checked fact -- is how wrong names reach the
    wiki.
    """

    prefix: str
    repo: str
    #: Index of the first member. ``Statue1`` is the first statue, so offset 1.
    offset: int
    #: Why this binding is believed: ``code``, ``count``, ``wiki``.
    evidence: str
    #: How to turn the index into the repository's own key, when position is not
    #: the right way in. ``2CardsA7.png`` is the card keyed ``A7``, so the card
    #: families bind with ``key = "A{index}"``. Empty means index by position.
    key: str = ""
    note: str = ""


@lru_cache(maxsize=1)
def asset_families() -> dict[str, FamilyBinding]:
    """Asset-family bindings, keyed by prefix.

    Raises:
        ValueError: If a binding is missing a field or names a duplicate prefix.
            A half-written binding would name assets after the wrong rows.
    """
    bindings: dict[str, FamilyBinding] = {}
    for entry in load("asset_families").get("family", []):
        try:
            binding = FamilyBinding(
                prefix=str(entry["prefix"]),
                repo=str(entry["repo"]),
                offset=int(entry.get("offset", 0)),
                key=str(entry.get("key", "")),
                evidence=str(entry["evidence"]),
                note=str(entry.get("note", "")),
            )
        except KeyError as missing:
            raise ValueError(
                f"An asset family binding has no {missing} field: {entry}"
            ) from None
        if binding.prefix in bindings:
            raise ValueError(f"Two bindings for the asset family {binding.prefix!r}.")
        bindings[binding.prefix] = binding
    return bindings


@dataclass(frozen=True, slots=True)
class SaveVerdict:
    """Whether a `save.<container>` attribute is real save state or a cache.

    Recorded by hand once the developer has said so (`docs/questions-for-the-
    developer.md`), so the generated question list never asks about the same
    container twice.
    """

    name: str
    #: `save` -- the player's own persisted state. `cache` -- a scratch value
    #: the developer recomputes rather than saves, as `DNSM` turned out to be.
    verdict: str
    evidence: str


@lru_cache(maxsize=1)
def save_verdicts() -> dict[str, SaveVerdict]:
    """Confirmed `save.<container>` verdicts, keyed by container name.

    Raises:
        ValueError: If an entry is missing a field. A half-recorded verdict
            would silently drop a container from the question list without
            anyone having actually answered for it.
    """
    verdicts: dict[str, SaveVerdict] = {}
    for entry in load("save_containers").get("container", []):
        try:
            verdict = SaveVerdict(
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                evidence=str(entry["evidence"]),
            )
        except KeyError as missing:
            raise ValueError(
                f"A save-container verdict has no {missing} field: {entry}"
            ) from None
        if verdict.verdict not in ("save", "cache"):
            raise ValueError(
                f"{verdict.name!r} has verdict {verdict.verdict!r}, not save/cache."
            )
        verdicts[verdict.name] = verdict
    return verdicts


def is_placeholder(key: str) -> bool:
    """Whether a key names a placeholder row.

    Placeholders stay in the ordered export -- the game indexes into these arrays,
    so positions matter -- but are kept out of the keyed export, where they are
    noise and where several rows named "FILLER" would collide.
    """
    return key.strip().lower() in placeholder_names()


@lru_cache(maxsize=1)
def skill_names() -> frozenset[str]:
    """Skills an item's power column can belong to.

    A set rather than a list: the only question ever asked of it is whether the
    last word of an item's internal name is one of these.
    """
    return frozenset(str(name) for name in load("item_tables")["skills"])


@lru_cache(maxsize=1)
def tool_skills() -> dict[str, str]:
    """Item type -> the skill that type's power belongs to."""
    return {str(k): str(v) for k, v in load("item_tables")["tool_skills"].items()}


@lru_cache(maxsize=1)
def pouches() -> dict[str, tuple[str, ...]]:
    """Carry-bag class -> the item categories that bag holds."""
    return {
        str(k): tuple(str(v) for v in values)
        for k, values in load("item_tables")["pouches"].items()
    }


@lru_cache(maxsize=1)
def stamp_books() -> tuple[str, ...]:
    """The three stamp books, in the order ``StampDescriptions`` lists them."""
    return tuple(str(name) for name in load("item_tables")["stamps"])


@lru_cache(maxsize=1)
def card_sets() -> tuple[str, ...]:
    """The card sets, in the order ``CardStuff`` lists them."""
    return tuple(str(name) for name in load("item_tables")["card_sets"])


@lru_cache(maxsize=1)
def obol_families() -> dict[str, str]:
    """Obol name suffix -> the family it stands for."""
    return {str(k): str(v) for k, v in load("item_tables")["obol_families"].items()}


@lru_cache(maxsize=1)
def name_conflicts() -> dict[str, str]:
    """Display name -> the disambiguated name the wiki uses instead."""
    return {str(k): str(v) for k, v in load("item_tables")["name_conflicts"].items()}
