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
- each :class:`Join` names a source with one row per thing and the key map from
  its key to the primary's (``"Bonus {}"`` reads cost ``"5"`` as ``"Bonus 5"``).
  ``drop`` names the source's fields that only repeat the key.

A table holding one row for the whole system (a shop's level steps, its rules)
is not one row per thing and is never joined: it stays its own repository.

**Nothing is filled.** A joined row the primary lacks, or a source with no rows
on a build where the primary has some, is a problem on the version; the
combined row then holds ``None`` for that source's fields. A field two sources
both hold is a declaration error.

**One join serves live builds and archived captures.** :func:`recompose` joins
the source rows a capture stored, so a capture written before a combined
repository existed reads as if it had held one, and History stays continuous.
"""

from __future__ import annotations

import typing
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, ClassVar

from pydantic import create_model

from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository


@dataclass(frozen=True)
class Join:
    """A source with one row per thing, joined onto the primary's rows."""

    #: The source repository.
    source: type[Repository[Any]]
    #: The primary's key for a source row, ``{}`` standing for the source's key.
    key: str = "{}"
    #: The source's fields left out: those that only repeat the key.
    drop: tuple[str, ...] = ()

    def primary_key(self, key: str) -> str:
        """The primary's key for the source's ``key``."""
        return self.key.format(key)

    def fields(self) -> tuple[str, ...]:
        """The source model's fields the combined row takes."""
        model = self.source.model_class()
        return tuple(name for name in model.model_fields if name not in self.drop)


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
        keyed = {id(row): key for key, row in primary.items()}
        joined = [self._joined(at, one, primary) for at, one in enumerate(self.joins)]
        model = type(self).row_model
        for row in primary.as_list:
            key = keyed.get(id(row))
            values = {name: getattr(row, name) for name in type(row).model_fields}
            for one, rows in zip(self.joins, joined, strict=True):
                found = rows.get(key) if key is not None else None
                values.update({name: getattr(found, name, None) for name in one.fields()})
            combined = typing.cast(M, model.model_validate(values))
            if key is None:
                self._items.append(combined)
            else:
                self._by_key[key] = combined
                self._items.append(combined)

    def losses(self) -> list[str]:
        """Every source field whose value the combined row does not hold as the source published it."""
        found: list[str] = []
        sources: list[tuple[Repository[Any] | None, tuple[str, ...], str]] = [
            (self._primary, tuple(self.primary.model_class().model_fields), "{}")
        ]
        sources += [(getattr(self, f"_join_{at}"), one.fields(), one.key) for at, one in enumerate(self.joins)]
        for source, fields, key_map in sources:
            if source is None:
                continue
            for key, row in source.items():
                combined = self.get(key_map.format(key))
                for name in fields:
                    if combined is None or getattr(combined, name) != getattr(row, name):
                        found.append(f"{type(source).__name__}[{key}].{name}")
        return found

    def _joined(self, at: int, one: Join, primary: Repository[Any]) -> dict[str, Any]:
        """The source's rows under the primary's keys, its strays reported."""
        source: Repository[Any] | None = getattr(self, f"_join_{at}")
        name = type(self).__name__
        if source is None or not len(source):
            if len(primary):
                self.version.problem(f"{name}: {one.source.__name__} has no rows on this build; its fields are empty")
            return {}
        rows = {one.primary_key(key): row for key, row in source.items()}
        for key in rows.keys() - primary.by_key.keys():
            self.version.problem(f"{name}: {one.source.__name__} row {key!r} matches no {self.primary.__name__} row")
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
    for one in combined.joins:
        model = one.source.model_class()
        for name in one.fields():
            if name in held:
                raise TypeError(
                    f"{combined.__name__}: {one.source.__name__}.{name} is also held by {held[name]}; "
                    f"drop it in the Join or rename it in the source"
                )
            held[name] = one.source.__name__
            info = model.model_fields[name]
            extra[name] = (typing.cast(Any, info.annotation) | None, None)
    made: type[Model] = create_model(
        f"{combined.__name__}Row",
        __base__=base,
        __module__=combined.__module__,
        __doc__=f"A {base.__name__} row joined with {', '.join(j.source.__name__ for j in combined.joins)}.",
        **extra,
    )
    return made


def recompose(keyed: Mapping[str, Any], combined: tuple[type[Combined[Any]], ...]) -> dict[str, Any]:
    """``keyed`` (``Folder/Repo -> rows``, as exported) with each combined repository it lacks joined from its sources.

    A capture that holds a combined repository already, or lacks its primary,
    is left as it is; a source the capture lacks adds no fields. Fields are read by their exported (camelCase) names.
    """
    from idleonwikibot.repos.places import key_of

    out = dict(keyed)
    by_name = {key.rpartition("/")[2]: key for key in keyed}
    for repo in combined:
        target = key_of(repo.__name__)
        if target in out or repo.primary.__name__ not in by_name:
            continue
        primary = out[by_name[repo.primary.__name__]]
        if not isinstance(primary, dict):
            continue
        rows = {key: dict(row) for key, row in primary.items()}
        for one in repo.joins:
            # A source the capture predates adds no fields: the capture did not have them.
            source = out.get(by_name.get(one.source.__name__, ""))
            if not isinstance(source, dict):
                continue
            under = {one.primary_key(key): row for key, row in source.items()}
            names = [exported_name(one.source.model_class(), name) for name in one.fields()]
            for key, row in rows.items():
                found = under.get(key) or {}
                row.update({name: found.get(name) for name in names})
        out[target] = rows
    return out


def exported_name(model: type[Model], field: str) -> str:
    """The name ``field`` is exported under: its alias."""
    info = model.model_fields[field]
    return info.serialization_alias or info.alias or field


def combined_repositories() -> tuple[type[Combined[Any]], ...]:
    """Every combined repository, in the registry's order."""
    from idleonwikibot.repos.registry import all_repositories

    return tuple(repo for repo in all_repositories() if issubclass(repo, Combined))


def source_names() -> frozenset[str]:
    """The class names of every repository a combined repository joins: sources, which the changelog files no page for."""
    return frozenset(source.__name__ for repo in combined_repositories() for source in repo.sources())
