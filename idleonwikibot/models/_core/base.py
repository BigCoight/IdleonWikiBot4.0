"""The base model.

**The model is only data.** Diffing, serialising and rendering live in their own
modules and operate *on* models, rather than being five jobs on one class.

Two behaviours remain on the model because they describe the data itself rather
than what is done with it:

``held()``
    A field built from several columns -- a curve and its two arguments --
    where three separate fields would publish meanings only true together.

``Meta.match_on``
    When I appear in a list, match me to my counterpart by this field rather than
    by position, so inserting an entry at the front does not report every later
    slot as changed.

``Meta.labels`` and ``Meta.hide``
    What a reader should call my fields, and which of them a changelog leaves
    out. Both are exceptions rather than declarations: a label is only written
    where the field's own name reads badly, and nothing is hidden unless
    somebody says so. A declaration that lists every field a model renders makes
    a change to a field nobody listed invisible; here the declaration decides
    naming and order, never whether a change is shown, and
    what ``hide`` leaves out is counted in the report rather than vanishing.

``Meta.title``
    Which of my fields is the name a reader knows a row by, where that is not
    ``display_name``. Thirty repositories are keyed by a bare number and eight
    of them ship a name, so a changelog headed ``225`` was printing the number
    over a row that said ``Castle Convene`` right underneath it. It is
    declared rather than derived because ``name`` is not reliably a name:
    ``Asset.name`` is the file's stem on 13,059 rows and disagrees with its own
    ``display_name`` on 5,252 of them, so a repository that guessed would head
    thousands of rows with a filename.

Together they are the whole of what a model declares about itself. Nothing here
is named for what it is not: a flag called ``shouldCompare`` whose ``False`` means
"do not decompose me" is read as "do not compare me" by everybody.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from typing import ClassVar, Literal, Self

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

from idleonwikibot.core.extract.errors import Carried
from idleonwikibot.core.extract.game_values import Json, JsonLike
from idleonwikibot.models._core.columns import (
    COLUMN_KEY,
    CURVE_KEY,
    LATE_KEY,
)
from idleonwikibot.models._core.cost import refuse_unknown
from idleonwikibot.models._core.field_reads import RecordParts, dumped, field_value
from idleonwikibot.models._core.model_options import META_KEYS as OPTION_KEYS
from idleonwikibot.models._core.model_options import Options, options_of

#: Everything a model's optional ``Meta`` block may declare.
#:
#: ``whole``    the model is one value (a drop, a curve, a range, a growth) and a
#:               changelog compares it whole, as one sentence: the sentence is a
#:               hand-written function in :mod:`core.diff.subjects`'s ``SAID``
#:               that carries **everything the fields carry**, and a test holds
#:               the flag and ``SAID`` to each other. ``render`` will not do: it
#:               is a summary, and on most models it drops fields --
#:               ``Source.render`` drops six.
#:
#: ``match_on``  in a list, match entries by this field rather than by position
#: ``width``     required row width for positional data; inferred if omitted
#: ``labels``    ``{field: "Name a reader knows it by"}``, for the changelog
#: ``hide``      fields a changelog leaves out, and says it has left out
#: ``title``     which field names a row, where that is not ``display_name``
#: ``kind``      which field says what *sort* of thing a row is, so a changelog
#:               can group the rows that changed under a heading per sort. Left
#:               undeclared where a repository's rows are all one sort, which is
#:               the ordinary case: a heading per row is no grouping at all.
#: ``reported_by`` ``{field: "the comparison that answers it better"}``. The
#:               changelog counts those rows and names where they are reported
#:               rather than listing them, which is not the same as hiding one.
#: ``drawn``    what sort of thing this model *is*, for a renderer with a way to
#:               draw one. A page heading a block `Detonation` can put the
#:               talent's icon beside it and link the talent's page; a terminal
#:               has no way to and writes the name. The value is a
#:               :class:`SubjectKind`, which is the same vocabulary a sentence
#:               uses to say what it is about.
#: ``follows``  a field worked out from others of the row, and which: its change is left out where one of them
#:               says the same one
#: ``costs``    what a level costs, a :class:`~idleonwikibot.models._core.cost.Cost` each
META_KEYS = OPTION_KEYS


class RowWidthError(Carried, ValueError):
    """A game row was not the width its model expects.

    Raised in both strict and lenient mode: a changed row width means the game's
    data layout moved, which is a code problem rather than a messy value.
    """

    def __init__(self, model: str, expected: int, actual: int, row: Sequence[Json]) -> None:
        self.model = model
        self.expected = expected
        self.actual = actual
        super().__init__(
            f"{model} expects a row of at least {expected} column(s), got {actual}. "
            f"The game's data layout may have changed.\n    row = {row!r}"
        )


class Model(BaseModel):
    """Base for every game data model."""

    # camelCase in the exported JSON and TypeScript, snake_case in Python. Fields
    # the game spells oddly (`Type`) override this with an explicit alias.
    # `from_attributes`: a code fact's record model (`facts/`) validates into a
    # row's model by its field names, so a repository hands a record or part
    # of one to a row without unpacking it into a dict first.
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
        from_attributes=True,
    )

    # `Meta` is deliberately NOT declared here. If the base declared it, every
    # subclass's `class Meta` would be an incompatible override and type checkers
    # would flag each one (Pylance reportIncompatibleVariableOverride). Instead it
    # is read into `meta_options` when the class is made, its keys and types
    # checked, so a typo such as `mach_on` fails loudly rather than being ignored.

    #: field name -> row index, harvested from ``column()`` at class creation.
    columns: ClassVar[dict[str, int]] = {}
    #: Which of those columns a later build added. A row that stops short of
    #: one is an older build, not a broken row.
    late_columns: ClassVar[frozenset[str]] = frozenset()
    #: Field name -> the held model's own field names and their positions, for
    #: a field :func:`held` binds across several columns.
    held_columns: ClassVar[dict[str, dict[str, int]]] = {}
    #: What the model's ``Meta`` declares, read when the class is made (:func:`options_of`).
    meta_options: ClassVar[Options] = Options()

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: object) -> None:
        """Harvest column indices once the model is fully built.

        Pydantic carries them on ``json_schema_extra``; they are moved onto the
        class and the entry cleared, so they do not leak into the JSON Schema
        which the TypeScript emitter reads.
        """
        super().__pydantic_init_subclass__()
        cls.meta_options = options_of(cls)
        refuse_unknown(cls.__name__, cls.meta_options.costs, frozenset(cls.model_fields))
        follows = cls.meta_options.follows
        if unknown := sorted({one for name, others in follows.items() for one in (name, *others)} - set(cls.model_fields)):
            raise TypeError(f"{cls.__name__}.Meta: follows names no field of the row: {unknown}")
        # Start from whatever the parent already harvested. The scan below pops
        # `column` out of each field's schema extra, and `model_fields` are
        # shared with the parent -- so by the time a subclass is built the
        # parent's fields no longer carry their column and a subclass would come
        # out knowing only the columns it declared itself.
        harvested: dict[str, int] = dict(cls.columns)
        late: set[str] = set(cls.late_columns)
        gathered: dict[str, dict[str, int]] = dict(cls.held_columns)
        for name, field in cls.model_fields.items():
            extra = field.json_schema_extra
            if isinstance(extra, dict) and COLUMN_KEY in extra:
                harvested[name] = int(extra.pop(COLUMN_KEY))  # type: ignore[arg-type]
                if extra.pop(LATE_KEY, None):
                    late.add(name)
                if not extra:
                    field.json_schema_extra = None
            if isinstance(extra, dict) and CURVE_KEY in extra:
                gathered[name] = dict(extra.pop(CURVE_KEY))  # type: ignore[arg-type]
                if not extra:
                    field.json_schema_extra = None
        cls.columns = harvested
        cls.late_columns = frozenset(late)
        cls.held_columns = gathered

    # ------------------------------------------------------------------
    # Meta access, tolerant of a subclass declaring only part of a Meta
    # ------------------------------------------------------------------

    @classmethod
    def declared(cls, name: Literal["hide", "show"]) -> set[str]:
        """A ``Meta`` list (``hide``, ``show``) joined over the model and its ancestors.

        A subclass declaring a ``Meta`` of its own replaces its parent's, so the
        list is joined over the inheritance rather than read off one class: a
        field is hidden or shown by the model that declares it, wherever it is
        held.
        """
        found: set[str] = set()
        for one in cls.__mro__:
            if issubclass(one, Model):
                options = one.meta_options
                found |= set(options.hide if name == "hide" else options.show)
        return found

    @classmethod
    def match_on(cls) -> str | None:
        return cls.meta_options.match_on

    # ------------------------------------------------------------------
    # Construction from game data
    # ------------------------------------------------------------------

    @classmethod
    def expected_width(cls) -> int:
        """How many columns a row must have for this model to read it.

        The columns every build has. A column declared ``late`` is one a patch
        added, so requiring it would refuse every row of every build before that
        patch -- and refusing them all is indistinguishable, on a comparison,
        from the game having invented the whole table.
        """
        declared = cls.meta_options.width
        if declared is not None:
            return declared
        required = [
            index
            for name, index in cls.columns.items()
            if name not in cls.late_columns
        ]
        # A column a nested field is built from is as required as any other:
        # the row is too short for the model either way.
        required += [
            index for columns in cls.held_columns.values() for index in columns.values()
        ]
        return max(required) + 1 if required else 0

    @classmethod
    def from_row(cls, row: Sequence[Json], **extra: object) -> Self:
        """Build from a positional game row.

        **The mapping is explicit and a short row is an error.** Mapping rows
        onto fields by declaration order means a column inserted by a patch
        shifts every later value into the wrong field, silently.

        Args:
            row: The split game row.
            **extra: Values not present in the row, e.g. a key derived by the
                repository from the row's position.

        Raises:
            RowWidthError: If the row is too short for the declared columns.
        """
        if not cls.columns:
            raise TypeError(
                f"{cls.__name__} has no column() fields; use model_validate for "
                f"keyed sections, or declare columns for positional rows."
            )
        expected = cls.expected_width()
        if len(row) < expected:
            raise RowWidthError(cls.__name__, expected, len(row), row)

        # A column a later build added is left out where the row stops short of
        # it, and the field takes its default -- left out rather than set to
        # None, so a field whose default is something else keeps it. Only a late
        # column can be past the end: `expected_width` has already refused a row
        # that does not reach every required one.
        values: dict[str, object] = {
            name: row[index]
            for name, index in cls.columns.items()
            if index < len(row)
        }
        # A held field is the one place a row's columns are gathered rather than
        # spread: three positions that are one thing arrive as one value, and
        # pydantic builds the model from it as it would from any nested dict.
        values.update(
            {
                name: {part: row[index] for part, index in columns.items()}
                for name, columns in cls.held_columns.items()
            }
        )
        values.update(extra)
        return cls.model_validate(values)

    @classmethod
    def from_entry(cls, entry: Mapping[str, JsonLike]) -> Self:
        """Build from a keyed game entry, as produced by the item and monster
        definitions. Only game data still in its JSON form comes in here; a model
        made from values already typed is built by its constructor, which the type
        checker reads field by field."""
        values: dict[str, JsonLike] = {**entry}
        return cls.model_validate(values)

    @classmethod
    def from_record(cls, record: BaseModel, /, **given: object) -> Self:
        """Build from a code fact's record model (``facts/``), or a part of one, read by field
        name as ``from_attributes`` reads an object: the record's fields this model declares, and
        ``given`` for those the record does not hold (a glyph's font, from the font holding it)."""
        return cls.model_validate(RecordParts(record, given) if given else record)

    @classmethod
    def from_record_or_none(cls, record: BaseModel | None) -> Self | None:
        """:meth:`from_record`, for a part the record may not hold: none where it holds none."""
        if record is None:
            return None
        return cls.from_record(record)

    @classmethod
    def from_records(cls, records: Iterable[BaseModel]) -> list[Self]:
        """Each of ``records`` as :meth:`from_record` reads it, in order."""
        return [cls.from_record(one) for one in records]

    @classmethod
    def from_records_or_none(cls, records: Iterable[BaseModel] | None) -> list[Self] | None:
        """:meth:`from_records`, for a list the record may not hold: none where it holds none."""
        if records is None:
            return None
        return cls.from_records(records)

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def render(self) -> str:
        """One-line rendering, used wherever a leaf model appears.

        Subclasses that set ``Meta.leaf`` should override this; it is what a diff
        shows instead of decomposing the model.
        """
        return "; ".join(f"{key}={value}" for key, value in dumped(self).items())

    def identity(self) -> str | None:
        """This model's value for ``Meta.match_on``, if it declares one."""
        field = self.match_on()
        if field is None:
            return None
        return str(field_value(self, field))
