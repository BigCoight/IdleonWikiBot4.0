"""A section of the build read into rows: one `Section`, its shape an option (its docstring says which)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Literal, overload

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.declared_sections import (
    DeclaredSection,
    Entries,
    GroupedSection,
    Joined,
    KeyedSection,
    OptionalValue,
    SectionRows,
    Value,
)


@overload
def Section[M: Model](model: type[M], name: str, entry: int | str | None = None, *, optional: bool = False,
                      position: str | None = None, start: int = 0) -> SectionRows[M]: ...
@overload
def Section[M: Model](model: type[M], name: str, entry: int | str | None = None, *, keyed: Literal[True],
                      optional: bool = False, position: str | None = None,
                      joined: Mapping[str, Joined] | None = None) -> KeyedSection[M]: ...
@overload
def Section[M: Model](model: type[M], name: str, entry: int | str | None = None, *, grouped: Literal[True],
                      optional: bool = False, position: str | None = None, start: int = 0, group: str | None = None,
                      joined: Mapping[str, Joined] | None = None) -> GroupedSection[M]: ...
@overload
def Section[M: Model](model: type[M], name: str, entry: int | str | None = None, *, one: Literal[True],
                      optional: Literal[False] = False) -> Value[M]: ...
@overload
def Section[M: Model](model: type[M], name: str, entry: int | str | None = None, *, one: Literal[True],
                      optional: Literal[True]) -> OptionalValue[M]: ...
@overload
def Section[M: Model](model: type[M], name: str, *, entries: tuple[int, ...]) -> Entries[M]: ...
def Section[M: Model](  # noqa: N802 -- declared as a kind, as the classes it folds were
        model: type[M], name: str, entry: int | str | None = None, *, keyed: bool = False, grouped: bool = False,
        one: bool = False, entries: tuple[int, ...] = (), optional: bool = False, position: str | None = None,
        start: int = 0, group: str | None = None, joined: Mapping[str, Joined] | None = None) -> DeclaredSection[M]:
    """A section of the build read into ``model`` rows, its shape the option given.

    Reads:
        One raw section the extractor wrote (``generated/sections/<v>/<Name>.json``), or one entry of a
        ragged one (``entry=``): a list of rows (``AtomInfo``: ``[["Hydrogen_-_Stamp_Decreaser", "1", ...], ...]``),
        a map (``keyed=True``: ``{"Copper": {...}, ...}``), a list of groups (``grouped=True``: the ``RandoListo``
        lists of lists), or one value (``one=True``). :mod:`~idleonwikibot.repos._core.section_kinds` says which
        shape a section has; ``docs/sections.md`` lists every section with the declaration that fits it.
    Gives:
        The rows, each read into the model named first, on the repository's attribute: by position
        (``dict[int, M]``), by key (``keyed``, ``dict[str, M]``), in groups (``grouped``, ``list[Group[M]]``), the one
        value (``one``, ``M``; ``optional=True`` gives ``None`` on a build without it), or several entries of a ragged
        section in the order named (``entries=(2, 5)``, ``tuple[M | None, ...]``). A row that does not fit is reported
        and left out.
    Use when:
        A repository reads the game's data as it ships: one table or value of the bundle.
    Not when:
        The input is a code fact's record (`FactGroups`, `FactEntries`), a rule's values (`Priced`, `Stepped`), or
        another repository's rows (`Combined` with `Join`).
    Example:
        ``achievements = Section(Texts, "RegAchieves")``, ``steam_numbers = Section(Wholes, "AchSteam2Reg", one=True)``
        (`AchievementRepo`); ``pools = Section(TextRows, "FishPools", keyed=True)`` (`CardDropChanceRepo`).

    Raises:
        TypeError: If two shapes are asked for.
    """
    if sum((keyed, grouped, one, bool(entries))) > 1:
        raise TypeError(f"{name}: one shape of keyed, grouped, one and entries")
    if keyed:
        return KeyedSection(model, name, entry, optional, position, joined)
    if grouped:
        return GroupedSection(model, name, entry, optional, position, start, group, joined)
    if one:
        return OptionalValue(model, name, entry) if optional else Value(model, name, entry)
    if entries:
        return Entries(model, name, *entries)
    return SectionRows(model, name, entry, optional, position, start)
