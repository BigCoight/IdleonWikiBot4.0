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
    Fields a changelog leaves out. Ships empty, and a hidden field is *counted*
    in the report rather than vanishing from it -- ``intToWiki`` filtered, which
    meant a field nobody had thought to list changing was invisible, and a
    changelog that can hide a change is not a changelog.

``Meta.title``
    Which field names a row, where that is not ``display_name``. Seven models
    declare it, all of them keyed by a bare number.

Nothing here is a format. A label is a name, not a table cell and not a wiki
parameter, so the same declaration serves the page, the terminal and the app --
which is the whole reason ``writeWiki`` did not come across with the rest.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from functools import cache
from typing import Any

from pydantic.alias_generators import to_camel

from idleonwikibot.models.base import Model
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.registry import all_repositories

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

    def name_of(self, row: Any) -> str:
        """The name the game gives one row, or empty when it gives none.

        **A name that is the key spelled back is not a name.** A heading that
        repeats the id says nothing, and hides that nothing is known.
        """
        if not isinstance(row, dict):
            return ""
        found = row.get(self.title_field)
        return found if isinstance(found, str) else ""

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
        return self.labels.get(key, key)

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
    thing with the part that matters restored: `UpgradeRepo` under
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
    labels = _declared(model, "labels")
    hidden = set(model.meta("hide", ()) or ())
    deferred = dict(model.meta("reported_by", {}) or {})
    keys: dict[str, str] = {
        name: _exported_key(model, name) for name in model.model_fields
    }
    declared = model.meta("title", None)
    sort = model.meta("kind", None)
    return RowStyle(
        title=title,
        category=category,
        labels={
            key: labels.get(name, name if PLACEHOLDER.fullmatch(name) else words(name))
            for name, key in keys.items()
        },
        order=tuple(keys.values()),
        hidden=frozenset(keys[name] for name in hidden if name in keys),
        reported_by={
            keys[name]: where for name, where in deferred.items() if name in keys
        },
        title_field=keys.get(str(declared), DISPLAY_NAME),
        kind_field=keys.get(str(sort), "") if sort else "",
    )


def style_of(repo: type[Repository[Any]]) -> RowStyle:
    """One repository's presentation, derived from its model and its overrides."""
    model = repo.model_class()
    return style_of_model(
        model, title_of(repo.__name__, model.__name__), repo.category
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
