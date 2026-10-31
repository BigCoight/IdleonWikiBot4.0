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
- the row's model, named by ``Combined[...]`` and declared beside the repository:
  the primary's model with each joined field written out as its source types it,
  ``| None`` (``class GuildBonusRow(GuildBonus)``, ``class GuildBonus(Combined[GuildBonusRow])``).
  The class refuses, when it is made, a row that lacks a joined field, types one
  otherwise than its source, or hides or shows one otherwise than its source.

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
order; :meth:`AnyCombined.losses` and the archive check compare that with a live
build of every extracted build.
"""

from __future__ import annotations

import typing
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from typing import ClassVar, Literal

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.field_reads import (
    JoinedParts,
    defaults_to_none,
    field_types,
    field_value,
)
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.override_joins import JoinOverride, named_in
from idleonwikibot.repos._core.repository_rows import row_key
from idleonwikibot.repos._core.rule_joins import RuleDeclaration, is_rule, rule_repository
from idleonwikibot.repos._core.version import Version


@dataclass(frozen=True)
class Join:
    """A source with one row per thing, joined onto the primary's rows."""

    #: The source repository, or a rule run on each primary row (its repository made with the combined one).
    source: type[AnyRepository] | RuleDeclaration
    #: The primary's key for a source row's value, ``{}`` standing for the value.
    key: str = "{}"
    #: The source field holding the value; the source's own key when unset.
    by: str | None = None
    #: What the value names: the primary's key, or its position in the ordered rows.
    to: Literal["key", "position"] = "key"
    #: Field values a source row must hold to join (``{"page": 0}``).
    where: Mapping[str, Json] = field(default_factory=dict)
    #: The source's fields left out: those that only repeat the key.
    drop: tuple[str, ...] = ()
    #: Source field -> its name in the combined row, for a name another source holds.
    rename: Mapping[str, str] = field(default_factory=dict)
    #: The field the source's row is held under whole, in place of its fields one by one.
    into: str | None = None
    #: Whether every primary row has a source row: one without is a problem.
    required: bool = False
    #: The primary row's field naming the source row's key, or a pattern over its fields (``"{repository}|{key}"``),
    #: or with ``to="position"`` a field naming its position in the source's rows; several primary rows may share one.
    on: str | None = None

    @property
    def repo(self) -> type[AnyRepository]:
        """The joined repository: the source, or the one made for its rule (:mod:`rule_joins`).

        Raises:
            TypeError: If read before the combined repository made it.
        """
        if is_rule(self.source):
            raise TypeError(f"{self.source.rule} is read before its combined repository made its repository")
        return self.source

    def field(self) -> str:
        """The field a rule's join fills: ``into``, else the one name it renames to."""
        named = self.into or next(iter(self.rename.values()), None)
        if named is None:
            raise TypeError(f"a joined {self.source!r} names no field (into= or rename=)")
        return named

    def fields(self) -> tuple[str, ...]:
        """The source model's fields the combined row takes, under their source names; none where it is held whole."""
        if self.into is not None:
            return ()
        model = self.repo.model_class()
        return tuple(name for name in model.model_fields if name not in self.drop)

    def named(self, name: str) -> str:
        """``name``'s field in the combined row."""
        return named_in(self.rename, name)

    def matched[T](self, rows: Mapping[str, T], read: Callable[[T, str], object], primary: list[str | None]) -> dict[str, str]:
        """The source key of each of ``rows``, under the primary's key it joins.

        ``primary`` is the primary's keys in its order (``None`` for a
        placeholder). A row whose value names no primary row is returned under
        ``"?<source key>"``, for the caller to report.
        """
        keys = set(filter(None, primary))
        found: dict[str, str] = {}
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
            found[target if target is not None else f"?{key}"] = key
        return found


def _position(value: object) -> int | None:
    """``value`` as a position, or ``None`` for one that is not a whole number."""
    if not isinstance(value, (int, float, str)):
        return None
    try:
        return int(value) if float(value) == int(value) else None
    except ValueError:
        return None


def _model_field(row: object, name: str) -> object:
    """A built row's field ``name``: the read :meth:`Join.matched` makes of a live source."""
    return field_value(row, name) if isinstance(row, Model) else None


class AnyCombined(AnyRepository):
    """A combined repository of any row model: the joins, read by what holds several."""

    #: The thing's own table: it keys and orders the rows.
    primary: ClassVar[type[AnyRepository]]
    #: The sources joined onto it.
    joins: ClassVar[tuple[Join, ...]] = ()
    #: The override tables joined onto it, each with its claim.
    overrides: ClassVar[tuple[JoinOverride, ...]] = ()

    def __init__(self, version: Version) -> None:
        super().__init__(version)
        #: The built primary and joined sources, kept with the rows they joined.
        self._sources: dict[type[AnyRepository], AnyRepository] = {}
        #: Each row's key in each source, by the row's identity.
        self._parts: dict[int, dict[type[AnyRepository], str]] = {}

    @classmethod
    def dependencies(cls) -> dict[str, type[AnyRepository]]:
        return {**super().dependencies(), "_primary": cls.primary}

    @classmethod
    def optional_dependencies(cls) -> dict[str, type[AnyRepository]]:
        joined = {f"_join_{at}": one.repo for at, one in enumerate(cls.joins)}
        return {**super().optional_dependencies(), **joined}

    @classmethod
    def sources(cls) -> tuple[type[AnyRepository], ...]:
        """The primary and every joined source."""
        return (cls.primary, *(one.repo for one in cls.joins))

    def built_sources(self) -> dict[type[AnyRepository], AnyRepository]:
        """The primary and each joined source this build has, built (the loader built them first)."""
        if not self._sources:
            loader = Loader.for_version(self.version)
            self._sources = {self.primary: loader.get(self.primary), **{
                one.repo: loader.get(one.repo) for one in self.joins if one.repo(self.version).sections_present()}}
        return self._sources

    def order(self) -> list[str | None]:
        """The primary's keys in its order, ``None`` for a placeholder."""
        primary = self.built_sources()[self.primary]
        keyed = {id(row): key for key, row in primary.items()}
        return [keyed.get(id(row)) for row in primary.as_list]

    def _named_on(self, one: Join, on: str, source: AnyRepository) -> dict[str, str]:
        """The source key each primary row's field ``on`` names, under the primary's key: the key itself, or with
        ``to="position"`` the source row at that position."""
        keys = list(source.by_key)
        found: dict[str, str] = {}
        for key, row in self.built_sources()[self.primary].items():
            value = row_key(on, key, row) if "{" in on else field_value(row, on)
            at = _position(value) if one.to == "position" else None
            named = (keys[at] if at is not None and 0 <= at < len(keys) else None) if one.to == "position" else str(value)
            if named is not None and named in source.by_key:
                found[key] = named
        return found

    def losses(self) -> list[str]:
        """Every source field whose value the combined row does not hold as the source published it."""
        found: list[str] = []
        sources = self.built_sources()
        for key, row in sources[self.primary].items():
            combined = self.get(key)
            for name in self.primary.model_class().model_fields:
                if combined is None or field_value(combined, name) != field_value(row, name):
                    found.append(f"{self.primary.__name__}[{key}].{name}")
        order = self.order()
        for one in self.joins:
            source = sources.get(one.repo)
            if source is None:
                continue
            matched = self._named_on(one, one.on, source) if one.on is not None else one.matched(source.by_key, _model_field, order)
            for key, at in matched.items():
                if key.startswith("?"):
                    continue  # matches no primary row: reported as a problem by build
                combined = self.get(key)
                for name in one.fields():
                    if combined is None or field_value(combined, one.named(name)) != field_value(source.require(at), name):
                        found.append(f"{one.repo.__name__}->{key}.{name}")
        return found


class Combined[R: Model](Repository[R], AnyCombined):
    """One row per thing, joined from :attr:`primary` and :attr:`joins`, each row the ``R`` it names."""

    def __init_subclass__(cls, **kwargs: object) -> None:
        super().__init_subclass__()
        try:
            primary = cls.primary
        except AttributeError:
            return  # a kind of combined repository, declaring no join of its own
        if cls.place is None:
            cls.place = primary.place
        cls.joins = tuple(replace(one, source=rule_repository(cls, one.field(), one.source)) if is_rule(one.source) else one
                          for one in cls.joins)
        cls.names_from = cls.names_from or primary.names_from
        cls.keys_are = cls.keys_are or primary.keys_are
        cls.ts_keyed = cls.ts_keyed or primary.ts_keyed
        faults = row_faults(cls)
        if faults:
            raise TypeError(f"{cls.__name__}: " + "; ".join(faults))

    def build(self) -> None:
        sources = self.built_sources()
        primary = sources[self.primary]
        order = self.order()
        joined = [self._joined(one, sources.get(one.repo), order) for one in self.joins]
        for row, key in zip(primary.as_list, order, strict=True):
            found = [(one, sources[one.repo].require(rows[key]) if key is not None and key in rows else None)
                     for one, rows in zip(self.joins, joined, strict=True)]
            parts = JoinedParts(
                row,
                {one.named(name): (part, name) for one, part in found for name in one.fields()},
                {one.into: part for one, part in found if one.into is not None},
            )
            combined = self.row().model_validate(parts, from_attributes=True)
            if key is not None:
                self._by_key[key] = combined
            self._items.append(combined)
            self._parts[id(combined)] = {
                **({self.primary: key} if key is not None else {}),
                **{one.repo: rows[key] for one, rows in zip(self.joins, joined, strict=True) if key is not None and key in rows},
            }
        if self.overrides:
            self._override()

    def _override(self) -> None:
        """Each joined row with its override rows' fields, the override files' claims reported."""
        problem = self.version.problem
        for key, row, made in with_overrides(list(self._by_key.items()), self.overrides, self.row(),
                                             lambda broken: problem(f"{type(self).__name__}: {broken}")):
            self._parts[id(made)] = self._parts.pop(id(row))
            self._items[self._items.index(row)] = made
            self._by_key[key] = made

    @classmethod
    def row(cls) -> type[R]:
        """The row model ``Combined[R]`` names, typed as the rows are: the class checked it when made
        (:func:`row_faults`), which the type checker cannot follow through a base."""
        return typing.cast("type[R]", cls.model_class())

    def part[S: Model](self, row: R, source: type[Repository[S]]) -> S | None:
        """``row``'s row in ``source`` (the primary or a joined one), typed as that source's model; ``None`` where it has none."""
        key = self._parts.get(id(row), {}).get(source)
        built = self.built_sources().get(source)
        return built.get(key) if key is not None and isinstance(built, source) else None

    def only[S: Model](self, source: type[Repository[S]]) -> S | None:
        """For a system's one-row repository: its row in ``source``; ``None`` on a build without it."""
        rows = self.as_list
        return self.part(rows[0], source) if rows else None

    def _joined(self, one: Join, source: AnyRepository | None, order: list[str | None]) -> dict[str, str]:
        """The source's keys under the primary's keys, its strays reported."""
        name = type(self).__name__
        if source is None or not len(source):
            if len(self.built_sources()[self.primary]):
                self.version.problem(f"{name}: {one.repo.__name__} has no rows on this build; its fields are empty")
            return {}
        if one.on is not None:
            return self._joined_on(one, one.on, source)
        rows = one.matched(source.by_key, _model_field, order)
        for key in rows:
            if key.startswith("?"):
                self.version.problem(f"{name}: {one.repo.__name__} row {key[1:]!r} matches no {self.primary.__name__} row")
        for key in (key for key in order if one.required and key is not None and key not in rows):
            self.version.problem(f"{name}: {self.primary.__name__} row {key!r} has no {one.repo.__name__} row")
        return rows

    def _joined_on(self, one: Join, on: str, source: AnyRepository) -> dict[str, str]:
        """:meth:`_named_on`, a source row no primary row names reported where the join is by position."""
        keys = list(source.by_key)
        found = self._named_on(one, on, source)
        if one.to == "position":
            for stray in (key for key in keys if key not in set(found.values())):
                self.version.problem(f"{type(self).__name__}: {one.repo.__name__} row {stray!r} is named by no {self.primary.__name__} row")
        return found


def row_faults(combined: type[AnyCombined]) -> list[str]:
    """What the declared row of ``combined`` gets wrong: a joined field missing, typed or hidden otherwise than its source."""
    row = combined.model_class()
    base = combined.primary.model_class()
    if not issubclass(row, base):
        return [f"its row {row.__name__} is not a {base.__name__}"]
    held = dict.fromkeys(base.model_fields, combined.primary.__name__)
    faults: list[str] = []
    for one in combined.joins:
        model = one.repo.model_class()
        wanted = {one.named(name): model.model_fields[name] for name in one.fields()}
        for target, info in wanted.items():
            if target in held:
                faults.append(f"{one.repo.__name__} holds {target}, which {held[target]} also holds; drop or rename it in the Join")
            held[target] = one.repo.__name__
            faults += _field_faults(row, target, field_types(info), one.repo.__name__)
        if one.into is not None:
            if one.into in held:
                faults.append(f"{one.repo.__name__} is held as {one.into}, which {held[one.into]} also holds")
            held[one.into] = one.repo.__name__
            faults += _field_faults(row, one.into, frozenset({model}), one.repo.__name__)
        for key in ("hide", "show"):
            said = {one.named(name) for name in model.declared(key) & set(one.fields())}
            given = row.declared(key) & set(wanted)
            if said != given:
                faults.append(f"{row.__name__} {key}s {sorted(given)} of {one.repo.__name__}'s fields, which {key}s {sorted(said)}")
    for joined in combined.overrides:
        for name in joined.fields:
            target = named_in(joined.rename, name)
            if target in held:
                faults.append(f"{joined.file.stem} holds {target}, which {held[target]} also holds")
            held[target] = joined.file.stem
            if target not in row.model_fields or not defaults_to_none(row.model_fields[target]):
                faults.append(f"{row.__name__} lacks {joined.file.stem}'s field {target} (| None = None)")
    return faults


def _field_faults(row: type[Model], name: str, wanted: frozenset[object], source: str) -> list[str]:
    """``row``'s field ``name`` against the types its source gives it, ``None`` allowed and the default."""
    info = row.model_fields.get(name)
    if info is None:
        return [f"{row.__name__} lacks {source}'s field {name}"]
    if field_types(info) != wanted or not defaults_to_none(info):
        return [f"{row.__name__}.{name} is not {source}'s type | None = None"]
    return []


def with_overrides[S: Model, R: Model](rows: Sequence[tuple[str, S]], overrides: Sequence[JoinOverride], model: type[R],
                                       problem: Callable[[str], None]) -> list[tuple[str, S, R]]:
    """Each of ``rows`` as ``model``, with its override rows' fields joined: each key, its row before and
    after. The override files' claims are reported through ``problem``."""
    matched = [one.matched(rows) for one in overrides]
    for broken in (one for _, breaks in matched for one in breaks):
        problem(broken)
    out: list[tuple[str, S, R]] = []
    for key, row in rows:
        joined = {named_in(one.rename, name): (found.get(key), name)
                  for one, (found, _) in zip(overrides, matched, strict=True) for name in one.fields}
        out.append((key, row, model.model_validate(JoinedParts(row, joined, {}), from_attributes=True)))
    return out
