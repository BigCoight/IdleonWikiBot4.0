"""How one repository's rows are named and shown in the changelog."""

from __future__ import annotations

import re
from dataclasses import dataclass, field, replace
from typing import Any

from idleonwikibot.core.diff.presentation.words import PLACEHOLDER, words
from idleonwikibot.core.diff.subjects import SubjectKind
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import placeholder_names

#: What every repository class in this project is called at the end of its name.
#: Dropped from a qualifier, because the answer a reader wants is `Companion`
#: and `CompanionRepo` is a class this project wrote.
REPOSITORY_SUFFIX = "Repo"


#: Where a capital starts a new word in a class name, as the wiki's own page
#: names split them. Unlike :func:`words` this only inserts a space: a qualifier
#: is a name, and `Armory upgrade` is a sentence fragment where
#: `Armory Upgrade` is what the page is called.
_QUALIFIER = re.compile(r"([a-z](?=[A-Z])|[A-Z](?=[A-Z][a-z]))")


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
