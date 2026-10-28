"""Combined repositories: one row per thing, joined from its source repositories.

A system often describes one thing in several tables: an arcade bonus in
``ArcadeShopInfo`` and its cost to max in a rule run. Each table stays a
**source** repository of its own, one game table or one code fact, so a break
stays contained to it. A :class:`Combined` repository joins the sources by key
into one row holding every field, and is what the changelog, History and the
wiki's subjects read. The sources stay in the export and the app as building
blocks; the changelog files no page for them.

The join is declared, never written by hand:

- ``primary`` is the thing's own table. It keys the rows and orders them, and
  its placeholders keep their places in the ordered view.
- each :class:`Join` names a source with one row per thing and how a source
  row finds its primary row: by its key or by one of its fields (``by``), read
  as the primary's key through a template (``"Bonus {}"``) or as the primary's
  position (``to="position"``). ``where`` keeps the source rows of one kind;
  ``drop`` leaves out fields that only repeat the key; ``rename`` names a
  field another source also holds; ``into`` holds the source's row whole under
  one field (a priced rule as one column: ``Join(FountainPriceRepo, into="cost")``).

A table holding one row for the whole system (a shop's level steps) is not one
row per thing and is never joined: it stays its own repository.

**Nothing is filled.** A source row matching no primary row, or a source with
no rows on a build where the primary has some, is a problem on the version; the
combined row then holds ``None`` for that source's fields. A field two sources
both hold is a declaration error.

**One join serves live builds and archived captures.** :func:`recompose` joins
the source rows a capture stored, so a capture written before a combined
repository existed reads as if it had held one, and History stays continuous.
A capture holds a repository's keyed rows only, so a position is read in their
order; :meth:`Combined.losses` and the archive check compare that with a live
build of every extracted build.
"""

from __future__ import annotations

import sys
import typing
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any, ClassVar, Literal

from pydantic import create_model

from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.version import Version

#: Reads a field off a row: an attribute of a model, or an exported name of a dict.
Read = Callable[[Any, str], Any]


@dataclass(frozen=True)
class Join:
    """A source with one row per thing, joined onto the primary's rows."""

    #: The source repository.
    source: type[Repository[Any]]
    #: The primary's key for a source row's value, ``{}`` standing for the value.
    key: str = "{}"
    #: The source field holding the value; the source's own key when unset.
    by: str | None = None
    #: What the value names: the primary's key, or its position in the ordered rows.
    to: Literal["key", "position"] = "key"
    #: Field values a source row must hold to join (``{"page": 0}``).
    where: Mapping[str, Any] = field(default_factory=dict)
    #: The source's fields left out: those that only repeat the key.
    drop: tuple[str, ...] = ()
    #: Source field -> its name in the combined row, for a name another source holds.
    rename: Mapping[str, str] = field(default_factory=dict)
    #: The field the source's row is held under whole, in place of its fields one by one.
    into: str | None = None

    def fields(self) -> tuple[str, ...]:
        """The source model's fields the combined row takes, under their source names; none where it is held whole."""
        if self.into is not None:
            return ()
        model = self.source.model_class()
        return tuple(name for name in model.model_fields if name not in self.drop)

    def named(self, name: str) -> str:
        """``name``'s field in the combined row."""
        return self.rename.get(name, name)

    def matched(self, rows: Mapping[str, Any], read: Read, primary: list[str | None]) -> dict[str, Any]:
        """The source ``rows`` under the primary's keys.

        ``primary`` is the primary's keys in its order (``None`` for a
        placeholder). A row whose value names no primary row is returned under
        ``"?<source key>"``, for the caller to report.
        """
        keys = set(filter(None, primary))
        found: dict[str, Any] = {}
        for key, row in rows.items():
            if any(read(row, name) != value for name, value in self.where.items()):
                continue
            value = key if self.by is None else read(row, self.by)
            target: str | None = None
            if self.to == "position":
                at = _position(value)
                target = primary[at] if at is not None and 0 <= at < len(primary) else None
            elif value is not None:
                target = self.key.format(value)
                target = target if target in keys else None
            found[target if target is not None else f"?{key}"] = row
        return found


def _position(value: Any) -> int | None:
    """``value`` as a position, or ``None`` for one that is not a whole number."""
    try:
        return int(value) if float(value) == int(value) else None
    except (TypeError, ValueError):
        return None


class Combined[M: Model](Repository[M]):
    """One row per thing, joined from :attr:`primary` and :attr:`joins`.

    Typed by the primary's model: every row is an instance of a model made
    from it (a subclass), with the joined fields added, so a reader of the
    primary's fields reads a combined row unchanged.
    """

    #: The thing's own table: it keys and orders the rows.
    primary: ClassVar[type[Repository[Any]]]
    #: The sources joined onto it.
    joins: ClassVar[tuple[Join, ...]] = ()
    #: The row model, made from the primary's and the joined sources' models.
    row_model: ClassVar[type[Model]]

    #: The built primary, set by the loader.
    _primary: Repository[Any]

    def __init__(self, version: Version) -> None:
        super().__init__(version)
        self._parts: dict[int, dict[type[Repository[Any]], Any]] = {}

    def __init_subclass__(cls, **kwargs: Any) -> None:
        super().__init_subclass__(**kwargs)
        if "primary" not in cls.__dict__:
            return
        if cls.place is None:
            cls.place = cls.primary.place
        cls.names_from = cls.names_from or cls.primary.names_from
        cls.keys_are = cls.keys_are or cls.primary.keys_are
        cls.ts_keyed = cls.ts_keyed or cls.primary.ts_keyed
        cls.row_model = combined_model(cls)
        # Named in its module, as the export and a process pool find a model.
        setattr(sys.modules[cls.__module__], cls.row_model.__name__, cls.row_model)

    @classmethod
    def model_class(cls) -> type[Model]:
        return cls.row_model

    @classmethod
    def dependencies(cls) -> dict[str, type[Repository[Any]]]:
        return {**super().dependencies(), "_primary": cls.primary}

    @classmethod
    def optional_dependencies(cls) -> dict[str, type[Repository[Any]]]:
        joined = {f"_join_{at}": one.source for at, one in enumerate(cls.joins)}
        return {**super().optional_dependencies(), **joined}

    @classmethod
    def sources(cls) -> tuple[type[Repository[Any]], ...]:
        """The primary and every joined source."""
        return (cls.primary, *(one.source for one in cls.joins))

    def build(self) -> None:
        primary = self._primary
        order = self._order()
        joined = [self._joined(at, one, order) for at, one in enumerate(self.joins)]
        model = type(self).row_model
        for row, key in zip(primary.as_list, order, strict=True):
            values = {name: getattr(row, name) for name in type(row).model_fields}
            for one, rows in zip(self.joins, joined, strict=True):
                found = rows.get(key) if key is not None else None
                values.update({one.named(name): getattr(found, name, None) for name in one.fields()})
                if one.into is not None:
                    values[one.into] = found
            combined = typing.cast(M, model.model_validate(values))
            self._parts[id(combined)] = {
                self.primary: row,
                **{one.source: rows.get(key) if key is not None else None for one, rows in zip(self.joins, joined, strict=True)},
            }
            if key is not None:
                self._by_key[key] = combined
            self._items.append(combined)

    def part[S: Model](self, row: M, source: type[Repository[S]]) -> S | None:
        """``row``'s row in ``source`` (the primary or a joined one), typed as that source's model; ``None`` where it has none."""
        return typing.cast(S | None, self._parts.get(id(row), {}).get(source))

    def only[S: Model](self, source: type[Repository[S]]) -> S | None:
        """For a system's one-row repository: its row in ``source``; ``None`` on a build without it."""
        rows = self.as_list
        return self.part(rows[0], source) if rows else None

    def losses(self) -> list[str]:
        """Every source field whose value the combined row does not hold as the source published it."""
        found: list[str] = []
        for key, row in self._primary.items():
            combined = self.get(key)
            for name in self.primary.model_class().model_fields:
                if combined is None or getattr(combined, name) != getattr(row, name):
                    found.append(f"{self.primary.__name__}[{key}].{name}")
        order = self._order()
        for at, one in enumerate(self.joins):
            source: Repository[Any] | None = getattr(self, f"_join_{at}")
            if source is None:
                continue
            for key, row in one.matched(source.by_key, getattr, order).items():
                if key.startswith("?"):
                    continue  # matches no primary row: reported as a problem by build
                combined = self.get(key)
                for name in one.fields():
                    if combined is None or getattr(combined, one.named(name)) != getattr(row, name):
                        found.append(f"{one.source.__name__}->{key}.{name}")
        return found

    def _order(self) -> list[str | None]:
        """The primary's keys in its order, ``None`` for a placeholder."""
        keyed = {id(row): key for key, row in self._primary.items()}
        return [keyed.get(id(row)) for row in self._primary.as_list]

    def _joined(self, at: int, one: Join, order: list[str | None]) -> dict[str, Any]:
        """The source's rows under the primary's keys, its strays reported."""
        source: Repository[Any] | None = getattr(self, f"_join_{at}")
        name = type(self).__name__
        if source is None or not len(source):
            if len(self._primary):
                self.version.problem(f"{name}: {one.source.__name__} has no rows on this build; its fields are empty")
            return {}
        rows = one.matched(source.by_key, getattr, order)
        for key in rows:
            if key.startswith("?"):
                self.version.problem(f"{name}: {one.source.__name__} row {key[1:]!r} matches no {self.primary.__name__} row")
        return rows


def combined_model(combined: type[Combined[Any]]) -> type[Model]:
    """The row model of ``combined``: the primary's, with each join's fields optional.

    Raises:
        TypeError: If two sources hold a field of one name, which the join
            would silently overwrite.
    """
    base = combined.primary.model_class()
    held = dict.fromkeys(base.model_fields, combined.primary.__name__)
    extra: dict[str, Any] = {}
    declared: dict[str, set[str]] = {"hide": set(), "show": set()}
    for one in combined.joins:
        model = one.source.model_class()
        for key, names in declared.items():
            names |= {one.named(name) for name in model.declared(key) & set(one.fields())}
        for name in one.fields():
            target = one.named(name)
            if target in held:
                raise TypeError(
                    f"{combined.__name__}: {one.source.__name__}.{name} is also held by {held[target]}; "
                    f"drop it or rename it in the Join"
                )
            held[target] = one.source.__name__
            info = model.model_fields[name]
            extra[target] = (typing.cast(Any, info.annotation) | None, None)
        if one.into is not None:
            if one.into in held:
                raise TypeError(f"{combined.__name__}: {one.source.__name__} is held as {one.into}, which {held[one.into]} also holds")
            held[one.into] = one.source.__name__
            extra[one.into] = (model | None, None)
    made: type[Model] = create_model(
        f"{combined.__name__}Row",
        __base__=base,
        __module__=combined.__module__,
        __doc__=f"A {base.__name__} row joined with {', '.join(j.source.__name__ for j in combined.joins)}.",
        **extra,
    )
    # The primary's own declarations stay; a joined field is hidden or shown
    # as its source's model declares it.
    parent = getattr(base, "Meta", None)
    made.Meta = type(  # type: ignore[attr-defined]
        "Meta",
        (parent,) if parent is not None else (),
        {key: tuple(sorted(names | base.declared(key))) for key, names in declared.items()},
    )
    return made


def recompose(keyed: Mapping[str, Any], combined: tuple[type[Combined[Any]], ...]) -> dict[str, Any]:
    """``keyed`` (``Folder/Repo -> rows``, as exported) with each combined repository it lacks joined from its sources.

    A capture that holds a combined repository already, or lacks its primary,
    is left as it is; a source the capture lacks adds no fields. Fields are
    read and written by their exported (camelCase) names.
    """
    from idleonwikibot.repos._core.places import key_of

    out = dict(keyed)
    by_name = {key.rpartition("/")[2]: key for key in keyed}
    for repo in combined:
        if repo.primary.__name__ not in by_name or repo.__name__ in by_name:
            continue
        target = key_of(repo.__name__)
        primary = out[by_name[repo.primary.__name__]]
        if not isinstance(primary, dict):
            continue
        rows = {key: dict(row) for key, row in primary.items()}
        for one in repo.joins:
            # A source the capture predates adds no fields: the capture did not have them.
            source = out.get(by_name.get(one.source.__name__, ""))
            if not isinstance(source, dict):
                continue
            model = one.source.model_class()

            def read(row: Any, name: str, model: type[Model] = model) -> Any:
                return row.get(exported_name(model, name)) if name in model.model_fields else None

            under = one.matched(source, read, list(rows))
            combined_model_ = repo.model_class()
            for key, row in rows.items():
                found = under.get(key) or {}
                row.update(
                    {exported_name(combined_model_, one.named(name)): read(found, name) for name in one.fields()}
                )
                if one.into is not None:
                    row[exported_name(combined_model_, one.into)] = under.get(key)
        out[target] = rows
    return out


def exported_name(model: type[Model], name: str) -> str:
    """The name field ``name`` is exported under: its alias."""
    info = model.model_fields[name]
    return info.serialization_alias or info.alias or name


def combined_repositories() -> tuple[type[Combined[Any]], ...]:
    """Every combined repository, in the registry's order."""
    from idleonwikibot.repos._core.registry import all_repositories

    return tuple(repo for repo in all_repositories() if issubclass(repo, Combined))


def source_names() -> frozenset[str]:
    """The class names of every repository a combined repository joins: sources, which the changelog files no page for."""
    return frozenset(source.__name__ for repo in combined_repositories() for source in repo.sources())
