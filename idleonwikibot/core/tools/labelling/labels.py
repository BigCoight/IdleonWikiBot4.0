"""What a person decided about a table: the labels the writer turns into files.

One :class:`TableLabels` per repository, one :class:`ColumnLabel` per column of
its section. The labels arrive from the screen as JSON and are checked here
before anything is rendered; :func:`problems` lists every reason a set of labels
cannot be saved, all at once, so a person fixes them in one pass.

**Every column is decided before a save.** A column is exported under a name,
or marked not exported. A named column whose meaning the game does not settle
is ``asked`` -- the name is then a proposal, and the column goes to the
developer's question list. An undecided column refuses the save, because a
column nobody looked at is indistinguishable, in the file, from one somebody
chose to drop.
"""

from __future__ import annotations

import keyword
import re
from dataclasses import asdict, dataclass, field
from typing import Any

from idleonwikibot.models.base import Model

#: The types a column may take, by the name `models.types` (or Python) gives them.
TYPES = ("DisplayText", "str", "Count", "Numeric", "Flag")

#: The repositories an item link names. A column referring to one of these also
#: needs the repository's `item_routes.toml` entry.
ITEM_REPOSITORIES = frozenset({"SpecificItemRepo", "ItemDetailRepo", "ItemRepo"})

#: Verdicts and shapes `bonus_fields.toml` and `item_routes.toml` accept.
BONUS_VERDICTS = ("Effect", "Label", "Requirement", "Reward", "Flavour", "Mixed", "Continuation")
BONUS_SHAPES = ("prose", "stat", "key", "none")
ROUTE_VERDICTS = ("Source", "Use", "SourceAndUse", "Mention")

CLASS_NAME = re.compile(r"[A-Z][A-Za-z0-9]*")
FIELD_NAME = re.compile(r"[a-z][a-z0-9_]*")
AREA_NAME = re.compile(r"[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)*")

#: Names a field may not take: the base model's own attributes.
RESERVED = frozenset(dir(Model)) | {"model_config", "Meta"}


@dataclass(slots=True)
class BonusChoice:
    """A text column's `bonus_fields.toml` verdict."""

    verdict: str
    shape: str
    reason: str


@dataclass(slots=True)
class ColumnLabel:
    """One column: exported under a name and a type, or not exported."""

    index: int
    exported: bool = True
    name: str = ""
    type: str = ""
    #: The evidence written beside the field: what the game does with the column.
    comment: str = ""
    asked: bool = False
    #: The repository whose keys the column holds, by class name; empty for none.
    refers: str = ""
    bonus: BonusChoice | None = None


@dataclass(slots=True)
class NeverShownLabel:
    """A row the game never shows: a field's value, and why."""

    field: str
    value: str
    reason: str


@dataclass(slots=True)
class RouteChoice:
    """The repository's `item_routes.toml` verdict, where a column names items."""

    verdict: str
    reason: str


@dataclass(slots=True)
class TableLabels:
    """Everything the writer needs for one repository."""

    #: The model's class name; the repository is this plus ``Repo``.
    name: str
    section: str
    #: One line saying what a row is, for the model's docstring.
    about: str = ""
    area: str = "misc"
    category: str = ""
    #: The field rows are keyed on; empty keys them by position.
    key: str = ""
    width: int = 0
    columns: list[ColumnLabel] = field(default_factory=list)
    never_shown: list[NeverShownLabel] = field(default_factory=list)
    route: RouteChoice | None = None

    @property
    def repository(self) -> str:
        return f"{self.name}Repo"

    def exported(self) -> list[ColumnLabel]:
        return [one for one in self.columns if one.exported]

    def field_names(self) -> set[str]:
        return {one.name for one in self.exported()}

    def as_json(self) -> dict[str, Any]:
        return asdict(self)


def from_json(payload: dict[str, Any]) -> TableLabels:
    """Labels as the screen posts them.

    Raises:
        ValueError: If a required key is missing or a value has the wrong
            kind; the message names it.
    """
    try:
        columns = [
            ColumnLabel(
                index=int(one["index"]),
                exported=bool(one.get("exported", True)),
                name=str(one.get("name", "")).strip(),
                type=str(one.get("type", "")),
                comment=str(one.get("comment", "")).strip(),
                asked=bool(one.get("asked", False)),
                refers=str(one.get("refers", "") or ""),
                bonus=BonusChoice(**one["bonus"]) if one.get("bonus") else None,
            )
            for one in payload.get("columns", [])
        ]
        return TableLabels(
            name=str(payload["name"]).strip(),
            section=str(payload["section"]),
            about=str(payload.get("about", "")).strip(),
            area=str(payload.get("area", "misc")).strip(),
            category=str(payload.get("category", "")).strip(),
            key=str(payload.get("key", "")),
            width=int(payload.get("width", 0)),
            columns=columns,
            never_shown=[NeverShownLabel(**one) for one in payload.get("never_shown", [])],
            route=RouteChoice(**payload["route"]) if payload.get("route") else None,
        )
    except (KeyError, TypeError) as error:
        raise ValueError(f"The labels are not complete: {error}") from None


def problems(labels: TableLabels, settled: frozenset[int] = frozenset()) -> list[str]:
    """Every reason these labels cannot be saved; empty when they can.

    Args:
        settled: Columns an existing model already declares and the labels
            leave unchanged. They are not asked for evidence they were written
            without: the screen edits what it is told to, not the rest.
    """
    found = []
    if not CLASS_NAME.fullmatch(labels.name):
        found.append(f"{labels.name!r} is not a class name: CamelCase, e.g. EvolvingBundle")
    if not AREA_NAME.fullmatch(labels.area):
        found.append(f"{labels.area!r} is not a folder name under models/ and repos/")
    if not labels.about:
        found.append("Say what one row is, in one line")
    seen: set[str] = set()
    for one in labels.columns:
        found.extend(_column_problems(one, seen, one.index in settled))
    names = labels.field_names()
    if labels.key and labels.key not in names:
        found.append(f"The key {labels.key!r} is not an exported column")
    for row in labels.never_shown:
        if row.field not in names:
            found.append(f"A never-shown row names {row.field!r}, which is not an exported column")
        if not row.reason.strip():
            found.append(f"The never-shown row {row.field} = {row.value!r} gives no reason")
    if any(one.refers in ITEM_REPOSITORIES for one in labels.exported()) and labels.route is None:
        found.append("A column names items: choose the repository's item route verdict")
    if labels.route is not None and (
        labels.route.verdict not in ROUTE_VERDICTS or not labels.route.reason.strip()
    ):
        found.append("The item route needs a verdict and a reason")
    return found


def _column_problems(one: ColumnLabel, seen: set[str], settled: bool = False) -> list[str]:
    """Why one column's label cannot be saved."""
    where = f"Column {one.index}"
    if not one.exported:
        return []
    if not one.name:
        return [f"{where} is undecided: name it, or mark it not exported"]
    found = []
    if not FIELD_NAME.fullmatch(one.name) or keyword.iskeyword(one.name):
        found.append(f"{where}: {one.name!r} is not a snake_case field name")
    elif one.name in RESERVED:
        found.append(f"{where}: {one.name!r} is the base model's own attribute")
    if one.name in seen:
        found.append(f"{where}: {one.name!r} names two columns")
    seen.add(one.name)
    if one.type not in TYPES:
        found.append(f"{where}: pick a type ({', '.join(TYPES)})")
    if not one.comment and not settled:
        found.append(f"{where}: write the evidence: what the game does with the column")
    if one.refers and not CLASS_NAME.fullmatch(one.refers):
        found.append(f"{where}: {one.refers!r} is not a repository's class name")
    if one.bonus is not None:
        if one.bonus.verdict not in BONUS_VERDICTS or one.bonus.shape not in BONUS_SHAPES:
            found.append(f"{where}: the bonus verdict or shape is not one of the declared ones")
        if not one.bonus.reason.strip():
            found.append(f"{where}: the bonus verdict gives no reason")
    return found


__all__ = [
    "BONUS_SHAPES",
    "BONUS_VERDICTS",
    "ITEM_REPOSITORIES",
    "ROUTE_VERDICTS",
    "TYPES",
    "BonusChoice",
    "ColumnLabel",
    "NeverShownLabel",
    "RouteChoice",
    "TableLabels",
    "from_json",
    "problems",
]
