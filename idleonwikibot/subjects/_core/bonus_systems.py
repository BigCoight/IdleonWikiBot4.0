"""The systems a bonus list names, each with how its rows are read."""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from typing import Any

from idleonwikibot.core.wiki.row_patterns import ABBREVIATIONS
from idleonwikibot.core.wiki.row_patterns import cased as _cased
from idleonwikibot.core.wiki.row_patterns import filled as _filled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import place_of
from idleonwikibot.repos._core.registry import all_repositories

#: A ``[[system]]`` key another reader takes: the row's rule as a calculator formula
#: (:func:`core.wiki.bonus_wording.formula_field`, :func:`core.wiki.bonus_wording.reads_save`), and
#: whether rows sharing a name are told apart by their own text (:func:`subjects._core.bonus_entries`).
READ_ELSEWHERE = frozenset({"formula", "reads_save", "apart_by_text"})


@dataclass(frozen=True, slots=True)
class System:
    """How one repository's rows read on the wiki."""

    repository: str
    #: The category cell's words; the repository's place names it where left out.
    system: str = ""
    page: str = ""
    name: str = "{name}"
    case: str = ""
    curve: str = ""
    counter: str = "level"
    #: Added to the level the box reads before the curve is run, where the row
    #: shows a level one past what the game counts (an RNG item's upgrades).
    offset: int = 0
    #: A fixed amount the game writes as ``[`` (a golden food's bonus).
    amount: str = ""
    #: The heading a grouped list puts the system under: the family of the
    #: place's area (World 2, Equipment) where left out.
    family: str = ""
    #: Where a curve is a number a level, the field holding what it starts from.
    base: str = ""
    #: The curve ``}`` stands for where the row has one of its own (a talent's
    #: second scaling); otherwise ``}`` is one plus ``{`` over 100.
    second: str = ""
    #: A fixed amount the row gives (no level): ``{`` is the number and ``}``
    #: one plus it over 100, as the sushi screen fills an unlock; with
    #: ``fixed_raw`` both are the number as it is (a lab jewel's).
    fixed: str = ""
    fixed_raw: bool = False
    #: Characters of the text that are display marks, not fills (an
    #: achievement's reward writes ``*``, ``{`` and ``&`` around a fixed amount).
    strip: str = ""
    #: Phrases the screen fills from a save, split by ``|`` and in any case, the
    #: text cut at the first with everything after it (a shrine's "AFK Time to
    #: next Lv", whose ``}`` is the hours left; :func:`core.wiki.bonus_wording.cut`).
    cut_from: str = ""
    #: The amount at each tier, where it grows by tier and not by level (a
    #: sigil's five): ``{`` reads them all, as ``Module:Alchemy`` writes them.
    tiers: str = ""
    #: The mark the curve fills as its value where it is not ``{`` (a gemstone's
    #: ``}``), and what ``{`` reads there instead (its ``+``).
    mark: str = "{"
    brace: str = ""
    #: Where ``mark``, ``brace`` and ``counter`` hold for some rows only: ``field=value``.
    mark_where: str = ""
    #: The wiki's names for the pages of a system the game shows over several
    #: (Superbits, Duperbits, Zuperbits), by page from 0; ``pages_from`` is the
    #: repository holding each row's ``page`` by the row's place. The row's
    #: system then reads "System (Page)".
    pages: tuple[str, ...] = ()
    pages_from: str = ""
    #: The row's curve for ``$`` where its screen computes one from the level
    #: (``dollar_curve``, from the system's fill repository).
    dollar: str = ""
    #: The field holding a curve for each mark of the text (a Lamp wish's
    #: ``{``, ``}`` and ``~``), each filled from its own.
    marks: str = ""
    #: The effect's words where the row holds them in pieces: ``{field}`` from
    #: the row, ``{#a}`` the amount's mark. "" takes the game's text as it is.
    text: str = ""


@cache
def bonus_systems() -> tuple[dict[str, System], dict[str, tuple[str, str]]]:
    """``overrides/wiki/bonus_systems.toml``: each repository's entry, and item types.

    Raises:
        ValueError: If a repository has two entries, or an entry names a field
            the file does not define.
    """
    raw = load("bonus_systems")
    by_name = {one.__name__: one for one in all_repositories()}
    systems: dict[str, System] = {}
    for entry in raw.get("system", []):
        placed = place_of(by_name[entry["repository"]])
        one = System(**{
            "system": placed.name,
            "family": placed.area.family,
            **{key: value for key, value in entry.items() if key not in READ_ELSEWHERE},
            "pages": tuple(entry.get("pages", ())),
        })
        if one.repository in systems:
            raise ValueError(f"bonus_systems: {one.repository} has two entries")
        systems[one.repository] = one
    types = {str(k): (str(v[0]), str(v[1])) for k, v in raw.get("item_types", {}).items()}
    return systems, types


def paged(source: Source, system: System, place: int | None, label: str) -> str:
    """The system's label with the page its row sits on, where the system names its pages."""
    by_name = {one.__name__: one for one in all_repositories()}
    if place is None or system.pages_from not in by_name:
        return label
    held = source.repo(by_name[system.pages_from]).get(str(place))
    page = getattr(held, "page", None)
    if not isinstance(page, int) or not 0 <= page < len(system.pages):
        return label
    return f"{label} ({system.pages[page]})"


def named(system: System, row: dict[str, Any], key: str, slot: int | None = None) -> str:
    name = _filled(system.name, row, 0, slot).strip() or key
    return _cased(name, ABBREVIATIONS) if system.case == "title" else name
