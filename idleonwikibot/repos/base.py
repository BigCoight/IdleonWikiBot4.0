"""The base repository.

A repository turns one or more extracted sections into models. Two properties
carry the weight:

*Instances, not class state.* A repository is an object; hold as many as you like.
Namespaces of classmethods holding their data in class attributes mean only one
version can exist at a time -- a comparison then has to parse one version, deep
copy the result out, then overwrite the shared state with the other, and two tests
in one process fight over the same globals.

*Declared dependencies, resolved automatically.* A dependency is an annotated
attribute, not a hand-written initialiser called in an order somebody maintains::

    class SpecificItemRepo(Repository[BaseItem]):
        details: ItemDetailRepo          # resolved and assigned by the loader
        cards: CardRepo

        def build(self) -> None:
            name = self.details.require("Copper").display_name   # fully typed

The loader reads those annotations, builds a graph, instantiates each repository
once per version in dependency order, and assigns them. Because the attribute is
annotated with its real type, mypy and your editor know what ``self.details`` is.
"""

from __future__ import annotations

import re
import sys
import typing
from abc import ABC, abstractmethod
from types import CodeType
from typing import Any, Literal, cast, get_type_hints

from pydantic import BaseModel, ValidationError

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.core.logic import new_account
from idleonwikibot.core.logic.run_rule import ReadsSave, refused_problem
from idleonwikibot.facts.rules import GameRule, Rules
from idleonwikibot.models.base import Model
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.never_shown import NeverShown
from idleonwikibot.repos.overrides import is_placeholder
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.reads import Reads, note_fact, note_repository, recording
from idleonwikibot.repos.version import Version

#: Where a repository's rows come from, as the export stamps it.
#:
#: ``table``    the game's data sections
#: ``code``     code facts and rules only; such a class is named ``…Facts``
#: ``server``   the game's server payload
#: ``derived``  other repositories, or more than one kind of source
#: ``hand``     the project's own files, and nothing the game ships
type Source = Literal["table", "code", "server", "derived", "hand"]

#: The sections the server pass writes.
SERVER_SECTIONS = frozenset({"_server_vars", "_server_vars_history", "_server_tournament"})


class DependencyCycle(Exception):
    """Repositories depend on each other in a loop."""

    def __init__(self, chain: list[str]) -> None:
        self.chain = chain
        super().__init__("Repository dependency cycle: " + " -> ".join(chain))


class Repository[T: Model](ABC):
    """Builds models for one kind of game data.

    Subclasses declare the sections they read, any repositories they depend on as
    annotated attributes, and implement :meth:`build`.
    """

    #: Section names this repository reads, as written by the extractor.
    sections: typing.ClassVar[tuple[str, ...]] = ()

    #: Alternative to ``sections``: read every section whose name starts with this,
    #: in natural order. Use it where the game keeps adding numbered modules --
    #: ``scripts.ItemDefinitions`` gained a sixth in 1.19. A hardcoded count
    #: reads an empty section when it is too high; a fixed list quietly misses
    #: the new one when it is too low.
    section_prefix: typing.ClassVar[str | None] = None

    #: The system (and subsystem) this repository belongs to, which also says
    #: where the export files it: ``Place("Sneaking")`` is ``World 6/Sneaking``.
    #: ``overrides/layout/places.toml`` says which area each system is in.
    place: typing.ClassVar[Place | None] = None

    #: Whether the TypeScript export keys entries by name rather than by position.
    #: Stated per repository, rather than decided by whether one happens to have
    #: filled its list as well as its dictionary.
    ts_keyed: typing.ClassVar[bool] = False

    #: Which of the game's two id namespaces this repository's keys live in, for
    #: repositories whose key is an internal id the game elsewhere gives a display
    #: name to. Setting it fills in the model's ``display_name``
    #: field as each row is recorded.
    #:
    #: Stated rather than guessed, because 52 ids are in *both* namespaces and
    #: mean different things in each -- see :mod:`repos.names`. Leave it unset for
    #: a repository whose key is not an internal id, and for the two that already
    #: resolve their own names.
    names_from: typing.ClassVar[NameSource | None] = None

    #: Which namespace this repository's keys are in, where that is *not* the
    #: same question as where its display names come from.
    #:
    #: `names_from` answers both at once and overwrites ``display_name`` from
    #: the shipped table, which is wrong for a repository that resolves its own:
    #: `SpecificItemRepo` is the answer to take where it and `ItemDetailRepo`
    #: disagree, on 280 rows, and setting `names_from` there would replace all
    #: 280 with the other repository's. So the fact a renderer wants -- *these
    #: keys are item ids* -- is declared on its own, and :meth:`key_namespace`
    #: is what to ask. Leave unset where `names_from` already says it.
    keys_are: typing.ClassVar[NameSource | None] = None

    #: Where this repository's rows sit inside its section, when they are not the
    #: section's own entries. ``(18, ",")`` reads as *element 18, split on
    #: commas*, which is where ``BigFishBonusRepo`` finds its rows inside the
    #: ragged ``Spelunky`` array.
    #:
    #: Declared so that a question about an unnamed column can address it the way
    #: the game's own data is shaped. Without it the only address available is a
    #: column number of the section's rows, which for a repository like that one
    #: names a column the section has not got -- a plausible-looking wrong answer
    #: rather than an admitted gap.
    row_path: typing.ClassVar[tuple[int, str] | None] = None

    #: Which of several sections this repository's rows -- and so its unnamed
    #: columns -- come from. Only needed where `sections` names more than one:
    #: with two sections, "column 6" does not say column 6 of *what*, and the
    #: question is only useful if it names the table. Left `None` by the
    #: repositories that read exactly one section, where there is nothing to
    #: disambiguate.
    columns_from: typing.ClassVar[str | None] = None

    #: Where the rows come from, stated only where :meth:`data_source` cannot
    #: work it out: a repository that reaches others through the loader rather
    #: than through annotated attributes.
    source: typing.ClassVar[Source | None] = None

    #: Whether this repository builds on a build with no facts section, reading
    #: its facts only where they are there. Older builds were extracted before
    #: the facts pass existed; a repository that is whole without its code facts
    #: says so here, and the facts section is then not one it needs.
    facts_optional: typing.ClassVar[bool] = False

    #: Rows the game ships and never shows a player, each a condition on a
    #: field with its reason. Such a row is left out of both views.
    never_shown: typing.ClassVar[tuple[NeverShown, ...]] = ()

    def __init_subclass__(cls, **kwargs: Any) -> None:
        """Add the facts section to ``sections`` for a repository that reads a fact.

        A repository reads a fact by handing a declaration to :meth:`fact` or
        :meth:`rule`, and a declaration is a module-level name: one that the
        class's own methods name is a fact it reads, so the section is listed
        without being written. Not for :attr:`facts_optional`, nor for a
        repository whose sections come from a prefix.
        """
        super().__init_subclass__(**kwargs)
        if cls.facts_optional or cls.section_prefix is not None or FACTS_SECTION in cls.sections:
            return
        if _reads_a_fact(cls):
            cls.sections = (*cls.sections, FACTS_SECTION)

    @classmethod
    def reads_facts(cls) -> bool:
        """Whether this repository reads a code fact, needed or not."""
        return FACTS_SECTION in cls.sections or (cls.facts_optional and _reads_a_fact(cls))

    def __init__(self, version: Version) -> None:
        self.version = version
        self._by_key: dict[str, T] = {}
        self._items: list[T] = []

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.version.version!r}, {len(self)} items)"

    def __len__(self) -> int:
        return len(self._items)

    # ------------------------------------------------------------------
    # Building
    # ------------------------------------------------------------------

    @abstractmethod
    def build(self) -> None:
        """Read this repository's sections and populate it.

        Called once by the loader, after dependencies are assigned.
        """

    def resolved_sections(self) -> tuple[str, ...]:
        """The sections to read for this version.

        Usually just ``sections``. When ``section_prefix`` is set, the version is
        asked what it actually has, so a module the game adds later is picked up
        without a code change.

        Raises:
            SectionNotFound: If a prefix matches nothing.
        """
        if self.section_prefix is None:
            return self.sections
        matched = [
            name
            for name in self.version.available_sections()
            if name.startswith(self.section_prefix)
        ]
        if not matched:
            raise SectionNotFound(f"{self.section_prefix}*", self.version.version)
        return tuple(sorted(matched, key=_natural_key))

    def section(self, name: str | None = None) -> Any:
        """Load one of this repository's sections.

        Args:
            name: Section to load. Defaults to the first resolved one.

        Raises:
            SectionNotFound: If the section is missing for this version.
                Returning an empty string here loses the section silently.
        """
        if name is None:
            resolved = self.resolved_sections()
            if not resolved:
                raise TypeError(
                    f"{type(self).__name__} declares no sections; pass a name."
                )
            name = resolved[0]
        return self.version.section(name)

    def fact[M: BaseModel](self, fact: Fact[M]) -> M | None:
        """The record ``fact`` holds for this build, as its model, or ``None``; the ask is recorded."""
        held = self._read_fact(fact)
        # A retired fact with no record is the game's removal, not a break: the page may send.
        retired = (
            held is None
            and fact.retired_in is not None
            and self.version.has_section(FACTS_SECTION)
            and self.version.section(FACTS_SECTION).get(fact.name) is None
        )
        note_fact(fact.name, held is not None or retired)
        return held

    def _read_fact[M: BaseModel](self, fact: Fact[M]) -> M | None:
        """The record ``fact`` holds for this build, as its model, or ``None``.

        **A build extracted before a fact existed has no record of it**, and is
        not wrong for that; a build whose code moved has the facts section
        without the record, which is. The first answers ``None`` quietly, the
        second records a problem -- so a table short of its code-held column is
        always either explained by the build's age or reported. A fact the game
        retired (``Fact.retired_in``) has no record from that build on, and
        answers ``None`` quietly too. A record that no longer fits its model is
        reported the same way.
        """
        if not self.version.has_section(FACTS_SECTION):
            return None
        held = self.version.facts_read
        if fact.name not in held:
            record = self.version.section(FACTS_SECTION).get(fact.name)
            if record is None:
                if fact.retired_in is None:
                    self._fact_missing(fact.name)
                return None
            try:
                held[fact.name] = fact.gives.model_validate(record)
            except ValidationError as error:
                self.version.problem(
                    f"{type(self).__name__}: {fact.name} does not fit "
                    f"{fact.gives.__name__}: {error}"
                )
                return None
        return cast(M, held[fact.name])

    def _fact_missing(self, name: str) -> None:
        """Record once per repository that this build's facts lack ``name``."""
        said = (
            f"{type(self).__name__}: {name} is not in {FACTS_SECTION}; "
            f"the extract stage could not read it from this build's code"
        )
        if said not in self.version.warnings:
            self.version.problem(said)

    def rules[R: Rules](self, fact: Fact[R]) -> dict[str, GameRule] | None:
        """Every rule ``fact`` holds, ready to run, by branch key; ``None`` as :meth:`fact`."""
        found = self.fact(fact)
        return None if found is None else found.all()

    def rule[R: Rules](self, fact: Fact[R], key: str) -> GameRule | None:
        """The rule ``key`` of ``fact``, ready to run; ``None`` as :meth:`fact`.

        Raises:
            KeyError: If the fact holds no such branch.
        """
        found = self.fact(fact)
        return None if found is None else found.rule(key)

    @classmethod
    def data_source(cls) -> Source:
        """Where this repository's rows come from: :attr:`source`, or worked out.

        The kinds of input it reads -- game tables, the server's payload, code
        facts, other repositories -- decide it: one kind is that kind (other
        repositories alone are ``derived``), the server's payload named by a
        game table is ``server``, any other mixture is ``derived``, and none the
        game ships is ``hand``.
        """
        if cls.source is not None:
            return cls.source
        sections = set(cls.sections) | ({cls.section_prefix} if cls.section_prefix else set())
        kinds: set[Source] = set()
        if sections & SERVER_SECTIONS:
            kinds.add("server")
        if cls.reads_facts():
            kinds.add("code")
        if sections - SERVER_SECTIONS - {FACTS_SECTION}:
            kinds.add("table")
        if cls.dependencies() or cls.optional_dependencies():
            kinds.add("derived")
        if not kinds:
            return "hand"
        if kinds == {"server", "table"}:
            return "server"
        return kinds.pop() if len(kinds) == 1 else "derived"

    def refused(self, what: str, error: Exception) -> None:
        """Report that a rule run for ``what`` (``row 6``) was refused, naming the term; a :class:`ReadsSave` is the row's own answer.

        **Every catch of** :class:`RuleRefused` **ends here or re-raises**, so a
        read that broke is listed on the checklist and holds the repository off
        the changelog, never published as a removed value.
        """
        if not isinstance(error, ReadsSave):
            self.version.problem(refused_problem(type(self).__name__, what, error))

    # ------------------------------------------------------------------
    # Contents. Both views preserve the order the game declared things in,
    # which matters: some data is positional and the TypeScript export is a list.
    # ------------------------------------------------------------------

    def add(self, key: str, value: T) -> None:
        """Record a model under a key, and in order.

        Placeholder rows -- ``FILLER``, ``UNDER CONSTRUCTION`` and friends -- are
        added to the ordered view only. The game indexes into these arrays, so
        dropping a placeholder outright would shift every later entry; but keying
        them serves nothing, and several rows sharing the name ``FILLER`` would
        collide with each other.
        """
        if self._never_shown(value):
            return
        self._resolve_name(key, value)
        # Both of the skip cases below still append: the ordered view has to hold
        # every row the game shipped, or indexes into it stop lining up.
        if self.is_placeholder(key, value):
            self._items.append(value)
            return
        if key in self._by_key:
            self.version.problem(
                f"{type(self).__name__}: duplicate key {key!r}; keeping the first "
                f"in the keyed view, both in the ordered one"
            )
            self._items.append(value)
            return
        self._by_key[key] = value
        self._items.append(value)

    def append(self, value: T) -> None:
        """Record a model that has no meaningful key."""
        if self._never_shown(value):
            return
        self._items.append(value)

    def append_named(self, key: str, value: T) -> None:
        """Record an ordered-only model that still has an id worth naming.

        `MonsterMapRepo` is the case: an enemy appearing on a second map is a real
        row with a real monster id, but it must not take the key the first one
        holds. Without this it would be the same monster, named in the keyed
        export and unnamed in the ordered one.
        """
        if self._never_shown(value):
            return
        self._resolve_name(key, value)
        self._items.append(value)

    def _never_shown(self, value: T) -> bool:
        """Whether a declaration in :attr:`never_shown` leaves this row out."""
        return any(one.matches(value) for one in self.never_shown)

    def _resolve_name(self, key: str, value: T) -> None:
        """Fill in ``display_name`` from the game's own tables, if opted in.

        Done here rather than at each construction site so that one resolver
        serves every repository and no row can be missed by an edit that forgets
        it -- and done *before* the placeholder and duplicate branches in
        :meth:`add`, because those rows still reach the ordered export.

        Raises:
            TypeError: If a repository names a source but its model has nowhere
                to put the answer. Silently resolving into nothing would leave
                the export exactly as it was and report success.
        """
        if self.names_from is None:
            return
        if "display_name" not in type(value).model_fields:
            raise TypeError(
                f"{type(self).__name__} sets names_from={self.names_from.value!r}, "
                f"but {type(value).__name__} has no `display_name` field to hold "
                f"the resolved name."
            )
        # Imported here rather than at module scope: that repository is built
        # on this class. Reached through the loader, so a repository that put
        # itself in its own name source is caught as a cycle rather than
        # deadlocking -- which is how the one real cycle here was found.
        from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo

        resolver = Loader.for_version(self.version).get(DisplayNameRepo)
        value.display_name = resolver.resolved(self.names_from, key)  # type: ignore[attr-defined]

    @classmethod
    def key_namespace(cls) -> NameSource | None:
        """Which of the game's namespaces this repository's keys live in.

        However it was declared. A repository that resolves its own names says
        so with :attr:`keys_are`; one that takes them from the shipped table has
        already said it with :attr:`names_from`.
        """
        return cls.keys_are or cls.names_from

    def is_placeholder(self, key: str, value: T) -> bool:
        """Whether this entry is padding rather than content.

        Override where a repository's padding is not recognisable from its key.
        """
        return is_placeholder(key)

    def get(self, key: str) -> T | None:
        return self._by_key.get(key)

    def require(self, key: str) -> T:
        """Fetch by key, failing loudly if absent.

        Printing a warning and returning an empty string instead puts a missing
        item on the wiki as blank text.

        Raises:
            KeyError: If the key is absent, naming the repository and the version.
        """
        try:
            return self._by_key[key]
        except KeyError:
            raise KeyError(
                f"{type(self).__name__} has no entry {key!r} in version "
                f"{self.version.version}"
            ) from None

    def at(self, index: int) -> T:
        return self._items[index]

    def contains(self, key: str) -> bool:
        return key in self._by_key

    @property
    def by_key(self) -> dict[str, T]:
        """Keyed view, in insertion order."""
        return dict(self._by_key)

    @property
    def as_list(self) -> list[T]:
        """Ordered view. The TypeScript export uses this."""
        return list(self._items)

    def items(self) -> list[tuple[str, T]]:
        return list(self._by_key.items())

    # ------------------------------------------------------------------
    # Loading
    # ------------------------------------------------------------------

    @classmethod
    def model_class(cls) -> type[Model]:
        """The model this repository produces, read from ``Repository[Model]``.

        Raises:
            TypeError: If the subclass did not parameterise ``Repository``.
        """
        for base in getattr(cls, "__orig_bases__", ()):
            args = typing.get_args(base)
            if args and isinstance(args[0], type) and issubclass(args[0], Model):
                return args[0]
        raise TypeError(
            f"{cls.__name__} does not declare its model; write "
            f"`class {cls.__name__}(Repository[YourModel])`."
        )

    @classmethod
    def dependencies(cls) -> dict[str, type[Repository[Any]]]:
        """Annotated attributes whose type is another repository.

        Raises:
            TypeError: If the class's annotations cannot be resolved, which
                happens when it is defined inside a function. Swallowing this
                would drop a dependency and leave the attribute unset, surfacing
                much later as an ``AttributeError`` far from its cause.
        """
        found: dict[str, type[Repository[Any]]] = {}
        try:
            hints = get_type_hints(cls)
        except NameError as error:
            # Swallowing this would silently drop a dependency and leave the
            # attribute unset, surfacing much later as an AttributeError.
            raise TypeError(
                f"Cannot resolve the annotations on {cls.__name__}: {error}. "
                f"Repository classes must be defined at module level so their "
                f"annotations can be resolved."
            ) from error
        for name, hint in hints.items():
            if name.startswith("_") or name in _NOT_DEPENDENCIES:
                continue
            origin = typing.get_origin(hint) or hint
            if isinstance(origin, type) and issubclass(origin, Repository):
                found[name] = origin
        return found

    @classmethod
    def optional_dependencies(cls) -> dict[str, type[Repository[Any]]]:
        """Attributes annotated ``SomeRepo | None``: built when the version has
        their sections, ``None`` when it does not.

        For data a later patch added to something older builds still have:
        an item exists before equipment sets do, and is simply in no set.
        """
        found: dict[str, type[Repository[Any]]] = {}
        for name, hint in get_type_hints(cls).items():
            if name.startswith("_") or name in _NOT_DEPENDENCIES:
                continue
            arguments = typing.get_args(hint)
            if type(None) not in arguments:
                continue
            for argument in arguments:
                if isinstance(argument, type) and issubclass(argument, Repository):
                    found[name] = argument
        return found

    def missing_section(self, seen: frozenset[str] = frozenset()) -> str | None:
        """The first section this repository, or one it requires, cannot read.

        Required dependencies count: a repository whose own sections exist but
        which depends on one whose sections do not cannot be built either.
        Optional dependencies do not. ``seen`` stops a dependency cycle here;
        the loader is what reports one.
        """
        try:
            resolved = self.resolved_sections()
        except SectionNotFound as error:
            return error.name
        absent = next(
            (name for name in resolved if not self.version.has_section(name)), None
        )
        if absent is not None:
            return absent
        here = seen | {type(self).__name__}
        for dependency in type(self).dependencies().values():
            if dependency.__name__ in here:
                continue
            absent = dependency(self.version).missing_section(here)
            if absent is not None:
                return absent
        return None

    def sections_present(self) -> bool:
        """Whether this repository, and everything it requires, can be built.

        Content added by a later patch has no section in an earlier one. That is
        not a fault, so callers that sweep every repository skip these rather than
        failing -- but a section a repository *should* have still raises when it is
        actually read.
        """
        return self.missing_section() is None

    @classmethod
    def load(cls, version: Version) -> Any:
        """Build this repository, and everything it depends on, for a version."""
        return Loader.for_version(version).get(cls)


def _reads_a_fact(cls: type) -> bool:
    """Whether a method of ``cls`` names a :class:`Fact` of its module."""
    module = sys.modules.get(cls.__module__)
    if module is None:
        return False
    names: set[str] = set()
    for value in vars(cls).values():
        function = getattr(value, "__func__", value)
        if isinstance(value, property):
            function = value.fget
        code = getattr(function, "__code__", None)
        stack = [code] if code is not None else []
        while stack:
            one = stack.pop()
            names.update(one.co_names)
            stack.extend(inner for inner in one.co_consts if isinstance(inner, CodeType))
    held = vars(module)
    return any(isinstance(held.get(name), Fact) for name in names)


# Class-level annotations that are configuration, not dependencies.
_NOT_DEPENDENCIES = {
    "sections",
    "section_prefix",
    "place",
    "ts_keyed",
    "names_from",
    "row_path",
    "columns_from",
    "source",
    "facts_optional",
    "version",
}


def _natural_key(name: str) -> tuple[object, ...]:
    """Sort `X`, `X2`, `X10` in that order rather than `X`, `X10`, `X2`."""
    return tuple(
        int(part) if part.isdigit() else part
        for part in re.split(r"(\d+)", name)
        if part
    )


class Loader:
    """Builds repositories in dependency order, once each per version."""

    def __init__(self, version: Version) -> None:
        self.version = version
        self._built: dict[type[Repository[Any]], Repository[Any]] = {}
        self._building: list[str] = []
        #: What each built repository read: its dependencies, sections and code facts.
        self.repo_reads: dict[str, Reads] = {}

    @classmethod
    def for_version(cls, version: Version) -> Loader:
        """Reuse one loader per version, so repositories are shared not rebuilt."""
        existing = getattr(version, "_loader", None)
        if isinstance(existing, cls):
            return existing
        loader = cls(version)
        version._loader = loader  # type: ignore[attr-defined]
        return loader

    def get(self, repo_cls: type[Repository[Any]]) -> Any:
        """Return the built instance of ``repo_cls``, building it if needed.

        Raises:
            DependencyCycle: If the repository is already being built further up
                this call, with the whole chain in the message.
        """
        name = repo_cls.__name__
        note_repository(name)
        if repo_cls in self._built:
            return self._built[repo_cls]

        if name in self._building:
            raise DependencyCycle([*self._building, name])
        self._building.append(name)
        own = Reads()
        try:
            with recording(own), new_account.recording(boundary=True) as filled:
                instance = repo_cls(self.version)
                for attribute, dependency in repo_cls.dependencies().items():
                    setattr(instance, attribute, self.get(dependency))
                for attribute, dependency in repo_cls.optional_dependencies().items():
                    present = dependency(self.version).sections_present()
                    setattr(instance, attribute, self.get(dependency) if present else None)
                instance.build()
            for term in filled:
                self.version.problem(new_account.filled_problem(name, term))
        finally:
            self._building.pop()
            self.repo_reads[name] = own

        self._built[repo_cls] = instance
        return instance

    def built(self) -> list[Repository[Any]]:
        """Everything built so far, in the order it finished building."""
        return list(self._built.values())

    @property
    def building(self) -> list[str]:
        """The repositories being built now, outermost first, by class name."""
        return list(self._building)
