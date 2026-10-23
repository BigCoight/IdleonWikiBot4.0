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

from typing import Any, ClassVar, Self

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

COLUMN_KEY = "column"

#: Marks a column a later build added. The archive holds 49 captures and the
#: game widens its rows: `CompanionDB` was eight columns in 1.19 and twelve in
#: 1.20. A model that requires the wider row reads **nothing** from the older
#: build, and a comparison across the two then reports every row as new -- 170
#: refusals on one side and 174 arrivals on the other, which is this project's
#: model reported as the game's news.
LATE_KEY = "late"

#: Marks a column whose meaning the game's code does not settle. Its field has a
#: name -- a proposed one, with what is known beside it -- and the column stays
#: on the developer's question list under its section and position.
ASKED_KEY = "asked"

#: Marks a column whose values are keys of another repository, by its class
#: name. The export reports every value that is not one.
REFERS_KEY = "refers"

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
META_KEYS = frozenset(
    {
        "match_on",
        "width",
        "labels",
        "hide",
        "show",
        "title",
        "kind",
        "reported_by",
        "first_only",
        "lift",
        "qualify",
        "drawn",
        "whole",
    }
)


def column(
    index: int,
    late: bool = False,
    asked: bool = False,
    refers: str | None = None,
    **kwargs: Any,
) -> Any:
    """Bind a field to a position in a space-separated game row.

    The game stores most of its data as ``"Quick_Ref_Access 500 1 0 ...".split(" ")``.
    Declaring the index on the field means a column shifting in a patch is fixed by
    editing the number next to the field that broke, and that unused columns simply
    go undeclared rather than needing placeholder fields.

    Args:
        index: Zero-based position in the row.
        late: True where a later build added this column and older ones do not
            have it. Such a column is **absent** rather than an error in a row
            that stops short of it, and the field takes its default. Declared
            per column rather than by loosening the width, because a row that
            lost a column is still the fault :class:`RowWidthError` exists to
            catch, and a blanket minimum could not tell the two apart.
        asked: True where nothing the game does with the column settles what it
            is. The name is then a proposal, and the column is asked about.
        refers: The class name of the repository whose keys this column
            holds, e.g. ``"SpecificItemRepo"``. Checked at export; the
            exported value is unchanged.
        **kwargs: Passed through to ``pydantic.Field``.

    Raises:
        ValueError: If the index is negative. Python would read -1 as the last
            column and quietly produce a plausible wrong value.
    """
    if index < 0:
        raise ValueError(f"Column index must not be negative, got {index}")
    extra = dict(kwargs.pop("json_schema_extra", {}) or {})
    extra[COLUMN_KEY] = index
    if asked:
        extra[ASKED_KEY] = True
    if refers is not None:
        extra[REFERS_KEY] = refers
    if late:
        extra[LATE_KEY] = True
        # A column that may be absent is a field that may be absent, so the two
        # are declared together rather than left to agree by hand.
        kwargs.setdefault("default", None)
    return Field(json_schema_extra=extra, **kwargs)


#: Marks a field built from several columns rather than one: ``{field: index}``
#: for the held model's own fields. A nested model is not a column, and three
#: columns that are one thing are not three fields.
CURVE_KEY = "curve"


def held(**columns: int) -> Any:
    """Bind a nested model to the columns its own fields come from.

    ``column()`` binds one field to one position, which is most of what the
    game's rows are. This is for the case a row holds a *thing* across several
    positions -- ``scaling=held(func=3, x1=1, x2=2)`` -- where declaring the
    three separately would publish three fields whose meanings are only true
    together.

    The columns need not be adjacent and need not be in the held model's own
    order: `GuildBonus` writes its function at column 6 and its arguments at 4
    and 5, and `ArcadeBonus` writes them at 3, 1 and 2.

    Args:
        **columns: The held model's field name to its zero-based position in
            the row.

    Raises:
        ValueError: If a position is negative, or if nothing was named. Python
            would read -1 as the last column and produce a plausible wrong
            value; an empty call is a field bound to nothing at all.
    """
    if not columns:
        raise ValueError("held() needs at least one column to bind")
    wrong = {name: index for name, index in columns.items() if index < 0}
    if wrong:
        raise ValueError(f"Column indices must not be negative, got {wrong}")
    return Field(default=None, json_schema_extra={CURVE_KEY: dict(columns)})


class RowWidthError(ValueError):
    """A game row was not the width its model expects.

    Raised in both strict and lenient mode: a changed row width means the game's
    data layout moved, which is a code problem rather than a messy value.
    """

    def __init__(self, model: str, expected: int, actual: int, row: list[Any]) -> None:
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
    # is read with getattr, and its keys are validated at class creation so a typo
    # such as `mach_on` fails loudly rather than being silently ignored.

    #: field name -> row index, harvested from ``column()`` at class creation.
    columns: ClassVar[dict[str, int]] = {}
    #: Which of those columns a later build added. A row that stops short of
    #: one is an older build, not a broken row.
    late_columns: ClassVar[frozenset[str]] = frozenset()
    #: Field name -> the held model's own field names and their positions, for
    #: a field :func:`held` binds across several columns.
    held_columns: ClassVar[dict[str, dict[str, int]]] = {}

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        """Harvest column indices once the model is fully built.

        Pydantic carries them on ``json_schema_extra``; they are moved onto the
        class and the entry cleared, so they do not leak into the JSON Schema
        which the TypeScript emitter reads.
        """
        super().__pydantic_init_subclass__(**kwargs)
        cls._check_meta()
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
    def _check_meta(cls) -> None:
        """Reject unknown ``Meta`` keys.

        Without this, ``mach_on = "item"`` would be silently ignored and the model
        would quietly diff by position instead of by key.
        """
        meta = cls.__dict__.get("Meta")
        if meta is None:
            return
        unknown = {
            name
            for name in vars(meta)
            if not name.startswith("_") and name not in META_KEYS
        }
        if unknown:
            raise TypeError(
                f"{cls.__name__}.Meta has unknown key(s) {sorted(unknown)}. "
                f"Valid keys are {sorted(META_KEYS)}."
            )

    @classmethod
    def meta(cls, name: str, default: Any = None) -> Any:
        return getattr(getattr(cls, "Meta", None), name, default)

    @classmethod
    def declared(cls, name: str) -> set[str]:
        """A ``Meta`` list (``hide``, ``show``) joined over the model and its ancestors.

        A subclass declaring a ``Meta`` of its own replaces its parent's, so the
        list is joined over the inheritance rather than read off one class: a
        field is hidden or shown by the model that declares it, wherever it is
        held.
        """
        found: set[str] = set()
        for one in cls.__mro__:
            found |= set(getattr(one.__dict__.get("Meta"), name, ()) or ())
        return found

    @classmethod
    def match_on(cls) -> str | None:
        matched: str | None = cls.meta("match_on", None)
        return matched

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
        declared = cls.meta("width", None)
        if declared is not None:
            return int(declared)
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
    def from_row(cls, row: list[Any], **extra: Any) -> Self:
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
        values: dict[str, Any] = {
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
    def from_entry(cls, entry: dict[str, Any], **extra: Any) -> Self:
        """Build from a keyed game entry, as produced by the item and monster
        definitions."""
        return cls.model_validate({**entry, **extra})

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------

    def render(self) -> str:
        """One-line rendering, used wherever a leaf model appears.

        Subclasses that set ``Meta.leaf`` should override this; it is what a diff
        shows instead of decomposing the model.
        """
        return "; ".join(f"{key}={value}" for key, value in self.model_dump().items())

    def identity(self) -> str | None:
        """This model's value for ``Meta.match_on``, if it declares one."""
        field = self.match_on()
        if field is None:
            return None
        return str(getattr(self, field))
