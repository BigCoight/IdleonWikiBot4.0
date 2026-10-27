"""A model's columns: how a field is declared, and the keys its metadata is held under."""

from __future__ import annotations

from typing import Any

from pydantic import Field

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
