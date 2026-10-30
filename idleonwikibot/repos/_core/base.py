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

import sys
import typing
from abc import ABC, abstractmethod
from types import CodeType
from typing import Any, Literal, Self, TypeIs, get_type_hints

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.facts import FACTS_SECTION, Fact
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.declared_rows import add_declared_rows
from idleonwikibot.repos._core.declared_sections import declared_sections
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.never_shown import NeverShown
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.repository_facts import _FactReads
from idleonwikibot.repos._core.repository_rows import ReadRows, _Rows
from idleonwikibot.repos._core.repository_sections import _SectionReads
from idleonwikibot.repos._core.version import Version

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


class AnyRepository(ReadRows, _SectionReads, _FactReads, ABC):
    """Builds models for one kind of game data: a repository of any model, as a mixed collection holds one.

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
        declared = [name for name, optional in declared_sections(cls) if not optional and name not in cls.sections]
        if declared:
            cls.sections = (*cls.sections, *(name for at, name in enumerate(declared) if name not in declared[:at]))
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

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.version.version!r}, {len(self)} items)"


    # ------------------------------------------------------------------
    # Building
    # ------------------------------------------------------------------

    @abstractmethod
    def build(self) -> None:
        """Read this repository's sections and populate it.

        Called once by the loader, after dependencies are assigned.
        """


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


    # ------------------------------------------------------------------
    # Contents. Both views preserve the order the game declared things in,
    # which matters: some data is positional and the TypeScript export is a list.
    # ------------------------------------------------------------------


    @classmethod
    def key_namespace(cls) -> NameSource | None:
        """Which of the game's namespaces this repository's keys live in.

        However it was declared. A repository that resolves its own names says
        so with :attr:`keys_are`; one that takes them from the shipped table has
        already said it with :attr:`names_from`.
        """
        return cls.keys_are or cls.names_from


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
    def dependencies(cls) -> dict[str, type[AnyRepository]]:
        """Annotated attributes whose type is another repository.

        Raises:
            TypeError: If the class's annotations cannot be resolved, which
                happens when it is defined inside a function. Swallowing this
                would drop a dependency and leave the attribute unset, surfacing
                much later as an ``AttributeError`` far from its cause.
        """
        found: dict[str, type[AnyRepository]] = {}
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
            if isinstance(origin, type) and issubclass(origin, AnyRepository):
                found[name] = origin
        return found

    @classmethod
    def optional_dependencies(cls) -> dict[str, type[AnyRepository]]:
        """Attributes annotated ``SomeRepo | None``: built when the version has
        their sections, ``None`` when it does not.

        For data a later patch added to something older builds still have:
        an item exists before equipment sets do, and is simply in no set.
        """
        found: dict[str, type[AnyRepository]] = {}
        for name, hint in get_type_hints(cls).items():
            if name.startswith("_") or name in _NOT_DEPENDENCIES:
                continue
            arguments = typing.get_args(hint)
            if type(None) not in arguments:
                continue
            for argument in arguments:
                if isinstance(argument, type) and issubclass(argument, AnyRepository):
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
    def load(cls, version: Version) -> Self:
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


class Repository[T: Model](_Rows[T], AnyRepository):
    """A repository of ``T`` rows."""

    def build(self) -> None:
        """Without a build of its own: its one declared row section's rows (:func:`add_declared_rows`)."""
        add_declared_rows(self)

    def is_row(self, row: Model) -> TypeIs[T]:
        """Whether ``row`` is this repository's model."""
        return isinstance(row, self.model_class())

    def __init__(self, version: Version) -> None:
        super().__init__(version)
        self._by_key: dict[str, T] = {}
        self._items: list[T] = []
