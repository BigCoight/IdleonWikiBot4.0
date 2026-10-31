"""The named stats, the views the bonus lists draw of them, and the stores that raise them."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models.overrides.names.stat_names import StatNamesFile
from idleonwikibot.repos._core.overrides.files import override_file


def stat_names() -> dict[str, str]:
    """``rule -> what a player calls it``, from ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If two rules share a name. A list called by name must find
            one stat.
    """
    names: dict[str, str] = {}
    seen: dict[str, str] = {}
    for entry in override_file(StatNamesFile).stat:
        rule, name = entry.rule, entry.name
        if name in seen:
            raise ValueError(f"stat_names: {name!r} names both {seen[name]} and {rule}")
        seen[name] = rule
        names[rule] = name
    return names


@dataclass(frozen=True, slots=True)
class StatView:
    """A list of one stat's grants that count against some monsters only:
    "Boss Damage" is the damage code's terms read for a hit on a boss."""

    rule: str
    target: str
    name: str


def stat_views() -> list[StatView]:
    """The ``[[view]]`` entries of ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If an entry has no evidence or its name is a stat's.
    """
    names = set(stat_names().values())
    views: list[StatView] = []
    for entry in override_file(StatNamesFile).view:
        if not entry.evidence:
            raise ValueError(f"stat_names view {entry}: needs evidence")
        if entry.name in names:
            raise ValueError(f"stat_names view {entry.name!r} is also a stat's name")
        views.append(StatView(entry.rule, entry.target, entry.name))
    return views


@dataclass(frozen=True, slots=True)
class StatStore:
    """A list of what a rule stores rather than returns: Talent Points also writes
    each talent's max level, and the terms that raise it are a stat of their own."""

    rule: str
    #: The game attribute the rule writes (``SkillLevelsMAX``).
    into: str
    name: str
    #: The repository whose keys the written entries are indexed by (a talent's
    #: id), so a row can say what it raises; "" for none.
    labels: str

    @property
    def id(self) -> str:
        return f"{self.rule}#{self.into}"


def stat_stores() -> list[StatStore]:
    """The ``[[store]]`` entries of ``overrides/names/stat_names.toml``.

    Raises:
        ValueError: If an entry has no evidence or its name is a stat's.
    """
    names = set(stat_names().values())
    stores: list[StatStore] = []
    for entry in override_file(StatNamesFile).store:
        if not entry.evidence:
            raise ValueError(f"stat_names store {entry}: needs evidence")
        if entry.name in names:
            raise ValueError(f"stat_names store {entry.name!r} is also a stat's name")
        stores.append(StatStore(entry.rule, entry.into, entry.name, entry.labels))
    return stores
