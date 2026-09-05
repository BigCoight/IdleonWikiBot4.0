"""The base model.

**The model is only data.** Diffing, serialising and rendering live in their own
modules and operate *on* models, rather than being five jobs on one class.

Two behaviours remain on the model because they describe the data itself rather
than what is done with it:

``Meta.leaf``
    Never decompose me. In a diff or in JSON I am one value, rendered through my
    formatter. This is why a recipe change reads ``5x Copper Ore`` on one line
    instead of an ``{item: ..., quantity: ...}`` tree.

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

#: Everything a model's optional ``Meta`` block may declare.
#:
#: ``leaf``      never decompose me; render as one value in diffs and JSON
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
META_KEYS = frozenset(
    {
        "leaf",
        "match_on",
        "width",
        "labels",
        "hide",
        "title",
        "kind",
        "reported_by",
        "first_only",
        "lift",
    }
)


def column(index: int, **kwargs: Any) -> Any:
    """Bind a field to a position in a space-separated game row.

    The game stores most of its data as ``"Quick_Ref_Access 500 1 0 ...".split(" ")``.
    Declaring the index on the field means a column shifting in a patch is fixed by
    editing the number next to the field that broke, and that unused columns simply
    go undeclared rather than needing placeholder fields.

    Args:
        index: Zero-based position in the row.
        **kwargs: Passed through to ``pydantic.Field``.

    Raises:
        ValueError: If the index is negative. Python would read -1 as the last
            column and quietly produce a plausible wrong value.
    """
    if index < 0:
        raise ValueError(f"Column index must not be negative, got {index}")
    extra = dict(kwargs.pop("json_schema_extra", {}) or {})
    extra[COLUMN_KEY] = index
    return Field(json_schema_extra=extra, **kwargs)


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
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        extra="forbid",
    )

    # `Meta` is deliberately NOT declared here. If the base declared it, every
    # subclass's `class Meta` would be an incompatible override and type checkers
    # would flag each one (Pylance reportIncompatibleVariableOverride). Instead it
    # is read with getattr, and its keys are validated at class creation so a typo
    # such as `mach_on` fails loudly rather than being silently ignored.

    #: field name -> row index, harvested from ``column()`` at class creation.
    columns: ClassVar[dict[str, int]] = {}

    @classmethod
    def __pydantic_init_subclass__(cls, **kwargs: Any) -> None:
        """Harvest column indices once the model is fully built.

        Pydantic carries them on ``json_schema_extra``; we move them onto the class
        and clear the entry so they do not leak into the generated JSON Schema,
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
        for name, field in cls.model_fields.items():
            extra = field.json_schema_extra
            if isinstance(extra, dict) and COLUMN_KEY in extra:
                harvested[name] = int(extra.pop(COLUMN_KEY))  # type: ignore[arg-type]
                if not extra:
                    field.json_schema_extra = None
        cls.columns = harvested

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
    def is_leaf(cls) -> bool:
        return bool(cls.meta("leaf", False))

    @classmethod
    def match_on(cls) -> str | None:
        matched: str | None = cls.meta("match_on", None)
        return matched

    # ------------------------------------------------------------------
    # Construction from game data
    # ------------------------------------------------------------------

    @classmethod
    def expected_width(cls) -> int:
        """How many columns a row must have for this model to read it."""
        declared = cls.meta("width", None)
        if declared is not None:
            return int(declared)
        if not cls.columns:
            return 0
        return max(cls.columns.values()) + 1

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

        values: dict[str, Any] = {
            name: row[index] for name, index in cls.columns.items()
        }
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
