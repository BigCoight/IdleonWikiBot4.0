"""What a repository's rows and fields are called when a person reads them.

The data diff compares exported JSON, so what it holds are internal ids and
camelCase field keys: ``CardRepo``, ``A0``, ``displayName``. That is the right
shape to compare and the wrong one to read. This is the layer that turns one
into the other.

**Derived by default, declared by exception.** A per-model list of which fields
render and under what name is 78 places to keep true across 78 repositories, most
of them saying nothing the field name did not already say. Here a title, a label
and an order all come from what the model already declares, and a model overrides
only where the derivation reads badly:

``Meta.labels``
    ``{field: "What a reader calls it"}``. The field's own name is used where
    this says nothing.

``Meta.hide``
    Fields a changelog leaves out, and a hidden field is *counted* in the report
    rather than vanishing from it. A filter that simply drops them makes a change
    to a field nobody thought to list invisible, and a changelog that can hide a
    change is not a changelog.

    **Declared by the model that owns the field, and only by it.** A repository
    whose row holds another model does not list that model's fields: the held
    model declares its own, and its declaration binds everywhere it is held. So
    ``Source.Meta.hide`` reaches ``ItemSourceRepo``'s own rows and the ``sources``
    on an item alike, and a field cannot be hidden in one place and shown in
    another by an oversight. :attr:`RowStyle.nested` is how the changelog gets
    from a field to the style of what is inside it.

``Meta.first_only``
    Fields the game writes as a list of which only the **first** element is a
    value. A monster's ``damages`` is the case: every one of the 409 has exactly
    two, the second is ``1`` on 398 of them, and the wiki's own enemy infobox
    has always read ``damages[0]`` as the attack and ignored the rest. Printing
    both puts a number on the page that means nothing and moves for reasons
    nobody can explain.

``Meta.show``
    Fields a changelog shows although their name is one of :data:`INTERNAL_KINDS`.
    A field named ``index``, ``position``, ``id``, ``slot``, ``source`` and the
    like is the game's or this project's bookkeeping, never what a player reads,
    and is hidden by that rule; a model holding one confirms it, with
    ``Meta.hide`` or ``Meta.show`` (``TomeLine.key_quantity`` is a quantity),
    and a test fails on a published model that has not.

``Meta.title``
    Which field names a row, where that is not ``display_name``. Seven models
    declare it, all of them keyed by a bare number.

Nothing here is a format. A label is a name, not a table cell and not a wiki
parameter, so the same declaration serves the page, the terminal and the app --
which is the whole reason ``writeWiki`` did not come across with the rest.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from functools import cache
from typing import Any, get_args, get_origin

from pydantic.alias_generators import to_camel

from idleonwikibot.core.diff.subjects import SubjectKind
from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import placeholder_names
from idleonwikibot.repos.places import folder_of
from idleonwikibot.repos.registry import all_repositories

#: What every repository class in this project is called at the end of its name.
#: Dropped from a qualifier, because the answer a reader wants is `Companion`
#: and `CompanionRepo` is a class this project wrote.
REPOSITORY_SUFFIX = "Repo"

#: Where a capital starts a new word in a class name, as the wiki's own page
#: names split them. Unlike :func:`words` this only inserts a space: a qualifier
#: is a name, and `Armory upgrade` is a sentence fragment where
#: `Armory Upgrade` is what the page is called.
_QUALIFIER = re.compile(r"([a-z](?=[A-Z])|[A-Z](?=[A-Z][a-z]))")

#: A field whose name says only where it sits in the game's row. Left exactly as
#: it is: `x1` admits that nobody knows what the column holds, and a prettified
#: "X 1" would only make the admission look like a name.
PLACEHOLDER = re.compile(r"[xi]\d+")

#: Where one word ends and the next begins in a camelCase name.
_WORDS = re.compile(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")

#: The field a row is named by unless its model says otherwise. A shipped name
#: is stored spaced in ``display_name``, so this is the derivation and
#: ``Meta.title`` is the exception -- and it is also what an
#: archived export of a repository this build no longer has falls back to.
DISPLAY_NAME = "displayName"

#: The words that make a field bookkeeping rather than a value: where a row
#: sits, what it is keyed or referenced by, where it came from, which of the
#: game's code blocks computes it. Read as whole words of the field's name
#: (``map_index``, ``companion_id``), never as substrings.
INTERNAL_KINDS = frozenset({
    "block", "code", "id", "ids", "idx", "index", "internal", "key", "keys", "order",
    "origin", "pos", "position", "ref", "reference", "references", "route",
    "routes", "row", "slot", "source", "sources",
})


def internal(name: str) -> bool:
    """Whether a field's name says it is bookkeeping (:data:`INTERNAL_KINDS`)."""
    return not PLACEHOLDER.fullmatch(name) and any(
        word in INTERNAL_KINDS for word in name.split("_")
    )


def unconfirmed(model: type[Model]) -> list[str]:
    """The model's own fields :func:`internal` names that it neither hides nor shows."""
    decided = model.declared("hide") | model.declared("show")
    own = model.__dict__.get("__annotations__", {})
    return sorted(
        name for name in own
        if name in model.model_fields and internal(name) and name not in decided
    )


@dataclass(frozen=True, slots=True)
class RowStyle:
    """How one repository's rows are named, ordered and labelled."""

    #: The repository, said the way a reader would say it: `Coral Reef Upgrade`.
    title: str
    category: str
    #: Exported field key -> the name to show. Every field the model declares is
    #: in here, so a key missing from it is a field the model no longer has --
    #: which an archived export can easily hold, and which is shown under its
    #: own key rather than dropped.
    labels: dict[str, str]
    #: Exported field keys in the model's own declaration order.
    order: tuple[str, ...]
    #: Exported field keys the model asks a changelog to leave out.
    hidden: frozenset[str]
    #: Exported field key -> the style of the model that field holds. Empty for
    #: every field holding a scalar, which is most of them. Built from the
    #: model's own annotations, so a model held in a list, in an optional or
    #: directly all reach the same place.
    nested: dict[str, RowStyle] = field(default_factory=dict)
    #: Exported field key -> where that field's changes are reported instead.
    #: Not hiding: a row whose every change is one of these is *counted* on the
    #: page and the reader is sent to the comparison that says it better.
    reported_by: dict[str, str] = field(default_factory=dict)
    #: The exported key of the field a row is named by.
    title_field: str = DISPLAY_NAME
    #: The exported key of the field saying what sort of thing a row is, from
    #: ``Meta.kind``. Empty where the model declares none, which is most of
    #: them: a repository whose rows are all one sort has nothing to group by.
    kind_field: str = ""
    #: Exported field keys whose value is a list of which only the first
    #: element means anything.
    first_only: frozenset[str] = frozenset()
    #: Fields whose contents are written on the row itself rather than under a
    #: heading of their own. A block carried in from another repository is the
    #: row -- a monster's `details`, a talent's `detail` -- and a heading saying
    #: so is a word standing between the reader and every field under it.
    #:
    #: Asked as the label is made rather than afterwards, so it binds wherever
    #: the model is held, exactly as `hidden` does: a talent lifts its `detail`
    #: on the talent's own page and inside the tab that lays it out.
    lifted: frozenset[str] = frozenset()
    #: The field that says *which* one this is, written after the name. A bonus
    #: granted by `Green Mushroom` does not say whether that is the monster, the
    #: card or a companion named after one, and the name alone is the same name
    #: in all three.
    qualify_field: str = ""
    #: The model this style describes. What lets a changed value be recognised
    #: as the *kind of thing* it is -- a drop, a source -- rather than as a dict
    #: with these keys in it.
    model: type[Model] | None = None
    #: The exported key of the field a row is keyed by, from ``Meta.match_on``.
    #: Written in the heading like the title is, so a row that arrived whole does
    #: not carry it twice.
    key_field: str = ""
    #: Which of the game's two namespaces this repository's rows are named in,
    #: from its own declaration. Written down there rather than guessed from the
    #: category, because 52 ids are in both -- and a renderer that reaches for an
    #: item's template on a monster's row draws a picture that is not there.
    #: None where a repository's keys are neither, which is most of them.
    names: NameSource | None = None
    #: What sort of thing this model is, where a renderer has a way to draw one.
    #: Read from the model's own `Meta.drawn`, so it holds wherever the model is
    #: held rather than only in the repository it is the row of.
    #:
    #: **Not the same question as :attr:`names`.** That says which namespace a
    #: repository's *keys* are in, and answers it for the row's heading; this
    #: says what the model is, and answers it for every place the model appears.
    drawn: SubjectKind | None = None
    #: Set on the style of a field holding a mapping of models
    #: (``dict[str, MaxLevelRule]``): its keys are names, not fields, and each
    #: value is a row of the model, so the model's declarations reach the values.
    by_key: bool = False

    def qualifier_of(self, row: Any) -> str:
        """Which one this is, where the model says a name is not enough.

        Written as a name rather than as the value: what carries the answer is
        the repository the row lives in, and `CompanionRepo` is a class this
        project wrote, not a word a reader has. Split on its capitals and with
        the suffix every one of them carries dropped, it is `Companion`.
        """
        if not self.qualify_field or not isinstance(row, dict):
            return ""
        found = row.get(self.qualify_field)
        if not isinstance(found, str) or not found:
            return ""
        return _QUALIFIER.sub(r"\1 ", found.removesuffix(REPOSITORY_SUFFIX)) or found

    def name_of(self, row: Any) -> str:
        """The name the game gives one row, or empty when it gives none.

        **A name that is the key spelled back is not a name.** A heading that
        repeats the id says nothing, and hides that nothing is known.

        **Neither is a placeholder.** Every one of the 278 cards is called
        `DONTFILL` in the item table, and a heading saying so is worse than one
        saying `CardsZ27`: the id at least identifies the row, where the
        placeholder identifies 278 of them and looks like a name while doing it.
        The list is the project's own, so a word the developer starts using is
        refused everywhere at once.
        """
        if not isinstance(row, dict):
            return ""
        found = row.get(self.title_field)
        if not isinstance(found, str) or found.strip().lower() in placeholder_names():
            return ""
        qualifier = self.qualifier_of(row)
        return f"{found} ({qualifier})" if qualifier else found

    def kind_of(self, row: Any) -> str:
        """What sort of thing one row is, or empty where nothing says.

        Read off the row rather than worked out, so a sort the game adds
        appears without anything here being edited. **Empty is not a sort**:
        a row whose kind field is blank groups with the rest under the
        repository's own heading rather than under a heading called nothing.
        """
        if not self.kind_field or not isinstance(row, dict):
            return ""
        found = row.get(self.kind_field)
        return found if isinstance(found, str) else ""

    @property
    def reported_labels(self) -> frozenset[str]:
        """The *labels* of the deferred fields, which is what a line carries."""
        return frozenset(self.label(key) for key in self.reported_by)

    def label(self, key: str) -> str:
        """What a reader calls one field.

        A key the model does not declare is still given its words. Two things
        put a key here and neither is a reason to show a reader camelCase: an
        archived export holding a field the model has since dropped, and a
        repository whose rows are **several models** -- `SpecificItemRepo`
        builds one of twenty by ``typeGen``, and its style is derived from the
        base, which declares five fields of the eighteen a helmet has.

        `PLACEHOLDER` keys are the exception and stay exactly as they are:
        ``x1`` admits that nobody knows what the column holds, and "X 1" would
        only make the admission look like a name.
        """
        found = self.labels.get(key)
        if found is not None:
            return found
        return key if PLACEHOLDER.fullmatch(key) else words(key)

    def within(self, key: str) -> RowStyle | None:
        """The style of the model one field holds, or None where it holds none.

        What makes ``Meta.hide`` reach a field the row's own model never
        declares: an item's ``sources`` are `Source` rows, and it is `Source`
        that says which of its fields a changelog leaves out.
        """
        if self.by_key:
            return replace(self, by_key=False)
        return self.nested.get(key)

    def rank(self, key: str) -> int:
        """Where a field sorts. Fields the model no longer declares go last."""
        return self.order.index(key) if key in self.order else len(self.order)


def split(name: str) -> list[str]:
    """A camelCase or snake_case name as its words."""
    return _WORDS.sub(" ", name).replace("_", " ").split()


def words(name: str) -> str:
    """A field name as a label: sentence case, acronyms left alone.

    Sentence case rather than title case, and the two are separated because a
    field is not a heading. `displayName` and `display_name` are the same field
    and have to come out the same way -- capitalising every word makes the
    camelCase one "Display Name" and the snake_case one "Display name", which
    would put the same field under two labels depending on how the model
    happened to spell it.

    **A name that already contains a space is left alone.** No field is spelled
    that way, so such a name is a key out of the data -- an actor called
    ``NPCs 18``, a region called ``Region 0`` -- and splitting it on its case
    boundaries as though it were a field turns ``NPCs 18`` into ``NP cs 18``.
    """
    if " " in name:
        return name
    parts = split(name)
    if not parts:
        return name
    rest = [part if part.isupper() else part[:1].lower() + part[1:] for part in parts[1:]]
    return " ".join([parts[0][:1].upper() + parts[0][1:], *rest])


def heading(name: str) -> str:
    """A class name as a heading, keeping the capitals it was written with."""
    return " ".join(split(name)) or name


def title_of(repo_name: str, model_name: str = "") -> str:
    """A repository, said the way a reader would say it.

    The repository's own name, except where the model's name says the same
    thing with the part that matters restored: `SpelunkingUpgradeRepo` under
    `world7/spelunking/` is `SpelunkingUpgrade`, and "Upgrade" on its own is a
    heading that could be any of eleven repositories. The repository still wins
    where it is the more specific of the two -- `OrionUpgradeRepo` and
    `PoppyUpgradeRepo` share the model `OwlUpgrade`, and collapsing them to one
    heading would merge two different things.
    """
    stem = repo_name.removesuffix("Repo")
    if model_name.endswith(stem) and len(model_name) > len(stem):
        return heading(model_name)
    return heading(stem)


def _exported_key(model: type[Model], name: str) -> str:
    """What one field is called in the exported JSON.

    The models declare their aliases through ``alias_generator=to_camel`` and a
    handful override it by hand, so the alias is asked for rather than
    recomputed -- the hand-written ones are exactly the fields that would be got
    wrong by recomputing.
    """
    info = model.model_fields[name]
    return info.alias or info.serialization_alias or to_camel(name)


def _declared(model: type[Model], key: str) -> dict[str, Any]:
    value = model.meta(key, None)
    return dict(value) if isinstance(value, dict) else {}


def style_of_model(model: type[Model], title: str, category: str = "") -> RowStyle:
    """One model's presentation: what its fields are called, and in what order.

    Split from :func:`style_of` so the declaration can be exercised without a
    repository around it -- the thing being declared is the model's, and a test
    that has to invent a repository to reach it is testing the wrong seam.
    """
    kin = [model, *_descendants(model)]
    labels: dict[str, str] = {}
    hidden: set[str] = set()
    shown: set[str] = set()
    deferred: dict[str, Any] = {}
    keys: dict[str, str] = {}
    for one in kin:
        labels.update(_declared(one, "labels"))
        hidden |= one.declared("hide")
        shown |= one.declared("show")
        deferred.update(one.meta("reported_by", {}) or {})
        keys.update(
            {name: _exported_key(one, name) for name in one.model_fields}
        )
    hidden |= {name for name in keys if internal(name) and name not in shown}
    declared = model.meta("title", None)
    sort = model.meta("kind", None)
    shape = model.meta("drawn", None)
    return RowStyle(
        title=title,
        category=category,
        labels={
            key: labels.get(name, name if PLACEHOLDER.fullmatch(name) else words(name))
            for name, key in keys.items()
        },
        order=tuple(keys.values()),
        hidden=frozenset(keys[name] for name in hidden if name in keys),
        nested={
            keys[name]: replace(
                style_of_model(held, title_of(held.__name__, held.__name__)),
                by_key=get_origin(one.model_fields[name].annotation) is dict,
            )
            for one in kin
            for name, held in _held_models(one).items()
        },
        reported_by={
            keys[name]: where for name, where in deferred.items() if name in keys
        },
        title_field=keys.get(str(declared), DISPLAY_NAME),
        kind_field=keys.get(str(sort), "") if sort else "",
        key_field=keys.get(str(model.match_on()), ""),
        model=model,
        first_only=frozenset(
            keys[name] for name in (model.meta("first_only", ()) or ()) if name in keys
        ),
        lifted=frozenset(
            keys[name] for name in (model.meta("lift", ()) or ()) if name in keys
        ),
        qualify_field=keys.get(str(model.meta("qualify", "") or ""), ""),
        drawn=SubjectKind(shape) if shape else None,
    )


def _descendants(model: type[Model]) -> list[type[Model]]:
    """Every model that inherits from this one, in name order.

    **A repository's declared model is not always the model of its rows.**
    `SpecificItemRepo` says `Repository[BaseItem]` and builds one of twenty
    subclasses per row, so a style read off the root alone knows five fields of
    a helmet's eighteen -- and, worse, silently drops what those twenty declare.
    `CardItem.Meta.hide` naming `card_data` did nothing at all, because the root
    has no such field for the name to match.

    So a style is built over the root **and everything that inherits it**: the
    rows a repository actually produces are what its presentation is about.
    Where two subclasses declare the same field name they agree about it -- they
    inherit the alias rule -- and the last one seen wins, which is the same
    answer either way.
    """
    found: dict[str, type[Model]] = {}
    stack = list(model.__subclasses__())
    while stack:
        one = stack.pop()
        if one.__name__ in found:
            continue
        found[one.__name__] = one
        stack.extend(one.__subclasses__())
    return [found[name] for name in sorted(found)]


def _held_models(model: type[Model]) -> dict[str, type[Model]]:
    """Each field of one model that holds another model, and which model.

    Reads the annotation rather than a row, so a field that happens to be empty
    on the build being read still knows what it holds. A model in a list, in
    an optional, or declared directly all answer the same -- those are the three
    shapes the models here use, and a field holding two different models is not
    one of them and is left out rather than guessed at.
    """
    found: dict[str, type[Model]] = {}
    for name, declared in model.model_fields.items():
        held = _model_in(declared.annotation)
        if held is not None and held is not model:
            found[name] = held
    return found


def _model_in(annotation: Any) -> type[Model] | None:
    """The `Model` a type holds, one container or union deep."""
    if isinstance(annotation, type) and issubclass(annotation, Model):
        return annotation
    inside = [
        found
        for argument in get_args(annotation)
        if (found := _model_in(argument)) is not None
    ]
    return inside[0] if len(inside) == 1 else None


def style_of(repo: type[Repository[Any]]) -> RowStyle:
    """One repository's presentation, derived from its model and its overrides."""
    model = repo.model_class()
    return replace(
        style_of_model(model, title_of(repo.__name__, model.__name__), folder_of(repo)),
        names=repo.key_namespace(),
    )


@cache
def styles() -> dict[str, RowStyle]:
    """Every repository's presentation, by repository name."""
    return {repo.__name__: style_of(repo) for repo in all_repositories()}


def style_for(name: str, category: str = "") -> RowStyle:
    """One repository's presentation, or a derived one for a name nothing claims.

    An archived export can name a repository this build no longer has -- that is
    what an archive is for. Falling back to the derivation rather than raising
    keeps such a comparison readable, and a repository that has genuinely gone
    is reported by the comparison itself rather than by a crash in the renderer.
    """
    found = styles().get(name)
    if found is not None:
        return found
    return RowStyle(
        title=title_of(name),
        category=category,
        labels={},
        order=(),
        hidden=frozenset(),
    )
