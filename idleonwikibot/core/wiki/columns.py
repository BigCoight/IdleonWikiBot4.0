"""The column kinds a declared table is made of: ``col.amount("Max Level", "max_level")``.

Each kind is a `Part` (``part.py``) registered under its ``kind``, the name of
the function in ``Module:GameTable``'s ``KINDS`` that draws it. **A new kind is
a class here and a function there, under the same name**; its ``options`` are
what it publishes beside the common ones (``head``, ``field``, ``id``,
``value``, ``before``, ``after``, ``bold``, ``italic``, ``small``, ``empty``).

A subject writes the kinds by their lowercase names, through the module:
``from idleonwikibot.core.wiki import columns as col``.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any

from idleonwikibot.core.wiki.curves import fitted_curve
from idleonwikibot.core.wiki.part import (
    Field,
    Noted,
    Part,
    Reader,
    RowFields,
    UnknownField,
    entries_of,
    entry_reader,
    named_in,
    records_of,
    said,
)
from idleonwikibot.models._core.field_reads import is_map


class Plain(Part):
    """The value as it stands: a name, a word the game writes."""

    kind = "plain"


class Name(Part):
    """A name as a table shows it: one the game writes in capitals gets capital initials (``T.name``)."""

    kind = "name"


class Amount(Part):
    """An amount, as ``{{Numdisplay}}`` draws it: the game's notation, the figure on hover;
    ``whole=True`` rounds it to a whole number first, as a table of counts writes it."""

    kind = "amount"
    options = ("whole",)


class Number(Part):
    """A number written in full: ``format`` a Lua format (``%.2f``), ``commas`` for an exact price.

    Plain digits by default (``0, 1, 2``); ``commas=True`` writes ``261,725``,
    as the guide asks of a price the reader pays. ``scale`` and ``offset``
    write ``value × scale + offset`` (a bonus as its multiplier, ``1 + value/100``).
    """

    kind = "number"
    options = ("format", "commas", "scale", "offset")


def base_fills(field: str) -> dict[str, Part | str]:
    """The fills a game screen writes for a bonus before the player's own multipliers.

    ``{`` the value, ``}`` the value as a multiplier (``1 + value / 100``), ``#``
    nothing: ``Module:GameTable``'s ``p.base``, as a text's ``fill=``.
    """
    return {
        "{": Number(field=field, format="%.10g"),
        "}": Number(field=field, format="%.10g", scale=0.01, offset=1),
        "#": "",
    }


class Chance(Part):
    """A probability from 0 to 1, as ``{{Chancedisplay}}`` draws it.

    A chance of 0 draws a dash (``{{Chancedisplay|0}}`` writes ``1 in INF``);
    ``zero`` is what it draws instead (``0%``).
    """

    kind = "chance"
    options = ("zero",)


class Text(Part):
    """The game's text: marks filled, ``@`` a line break, glyphs drawn (``T.text``).

    Options:
        fill: A mark to the part that fills it: ``{"{": PerLevel(field="per")}``.
        costs: A ``Costs`` part drawn straight after the text (a row's cost lines).
        without_totals: Leave out the lines reporting the player's running total.
        screen: The screen that writes the text, whose glyphs are drawn.
        marks: Further characters the screen fills, beyond the usual ``{}$~^#]``.
        bold_fills: Each fill in bold, as a board's text draws them.
        autolink: Link the terms ``Module:Autolink`` knows; ``"before"`` links the
            game's own words before the fills go in, so no fill is linked.
    """

    kind = "text"
    options = ("fill", "costs", "without_totals", "screen", "marks", "bold_fills", "autolink")


class Picture(Part):
    """A picture, its file named by a rule on the row.

    Args:
        file: The file name, a format string over the row's fields
            (``"Divinity Style {name}.png"``; ``{position}`` is the row's place,
            from 1) or a function of the row, None where the row has no
            picture. Published as ``<id>_file``.
        size: Its width in pixels.
        link: Where the picture links: a page, or "" for nowhere (the default).
            ``Field("name")`` links each to the row's own page.
        name: A field drawn after the picture, as text.
        sep: What sits between the picture and the name (a space).
        name_link: Link the name to its page.
        if_exists: Draw it only where its file is on the wiki, checked as the
            page renders: for a picture the wiki has not got and the game's
            files cannot supply. The commands report such a file without stopping.
    """

    kind = "picture"
    options = ("size", "link", "name", "sep", "name_link", "params", "if_exists")

    def __init__(self, head: str | None = None, file: str | Callable[[Any], str | None] = "", **kw: Any) -> None:
        if not file:
            raise TypeError("a picture needs file=, the rule naming its file")
        super().__init__(head, None, **kw)
        # Published beside the row's own fields, never over one: a picture of a
        # god is drawn from the god's name, and the name stays the key.
        self.field = f"{self.id}_file"
        self.rule = file

    def publish(self, read: Reader, row: Any, into: dict[str, Any]) -> None:
        name = self.rule(row) if callable(self.rule) else self.rule.format_map(RowFields(read, row))
        into[self.field or ""] = name
        self.publish_fields(read, row, into)
        named = self.settings.get("name")
        if isinstance(named, str):
            into[named] = said(read(row, named))
        self.publish_nested(read, row, into)


class Link(Part):
    """A link to the page the value names; ``to`` another target (a ``Field`` or a
    ``Noted``), the value drawn unlinked where a row's target is empty, and where
    the page does not exist with ``if_exists=True`` (a chest, a boss's phase)."""

    kind = "link"
    options = ("to", "if_exists")


class Area(Part):
    """A map's name as ``{{Area}}`` draws it: a link to its place, the world map on hover."""

    kind = "area"


class Tooltip(Part):
    """A value with text shown on hover (``hover``, a ``Field`` where it differs by
    row), linked to the page ``to`` names."""

    kind = "tooltip"
    options = ("hover", "to")


class Item(Part):
    """An item, as ``{{ItemDisplay}}`` draws it; ``quantity`` a part written before it (``1x``)."""

    kind = "item"
    options = ("quantity",)


class Coins(Part):
    """A price in coins, as ``{{Coindisplay}}`` draws it; ``format`` how the number is
    written to it (``%.0f`` for a sum written whole)."""

    kind = "coins"
    options = ("format",)


class Bits(Part):
    """A price in bits, as ``{{Bitsdisplay}}`` draws it."""

    kind = "bits"


class Price(Part):
    """A price in the currency the row names (``currency``, a field): bits and coins as
    their templates draw them, any other as an amount and the currency's picture."""

    kind = "price"
    options = ("currency",)


class Template(Part):
    """Any wiki template, its arguments written from the row's fields.

    ``Template("Class", "ClassIcon", "{class}", size=38)`` draws
    ``{{ClassIcon|Warrior|size=38}}``. Each argument is a format string over the
    row's fields; the fields it names are published. ``field`` names one the
    template is drawn only where the row has; ``empty`` draws in its place.
    """

    kind = "template"

    def __init__(self, head: str | None, template: str, *args: str, id: str | None = None,  # noqa: A002
                 field: str | None = None, **named: Any) -> None:
        common = {key: named.pop(key) for key in ("before", "after", "bold", "italic", "small", "empty",
                                                  "role", "chip", "align", "cell", "noted", "trim", "may_be_blank", "then", "under")
                  if key in named}
        super().__init__(head, field, id=id or template.lower(), **common)
        self.template, self.args, self.named = template, list(args), {k: str(v) for k, v in named.items()}

    def publish(self, read: Reader, row: Any, into: dict[str, Any]) -> None:
        for key in named_in([*self.args, *self.named.values()]):
            into[key] = said(read(row, key))
        if self.field:
            into[self.field] = said(read(row, self.field))
        self.publish_fields(read, row, into)
        self.publish_nested(read, row, into)

    def declaration(self, read: Reader, rows: Sequence[Any]) -> dict[str, Any]:
        return super().declaration(read, rows) | {"template": self.template, "args": self.args, "named": self.named}


class PerLevel(Part):
    """A value that grows with a level, as ``Module:PerLevel`` writes it.

    The field holds a curve (``fitted_curve``'s dict) or a number per level.
    ``form`` is the mark it stands for (``value``, ``multi``, ``up``);
    ``scale`` multiplies a number per level first (``0.01``, for a ``}`` written
    ``(1 + {0.05 per level})``).
    """

    kind = "perLevel"
    options = ("form", "scale")

    def prepare(self, value: Any) -> Any:
        """A fitted curve (``models.common.level_curve``) as its data; a number as it is.

        A constant curve is published as None: the mark is then the game's number, which a page writes as it stands.
        """
        if hasattr(value, "kind") and not is_map(value):
            return fitted_curve(value)
        return said(value)


class Costs(Part):
    """Cost lines a row's level box drives (``T.costs``).

    Args:
        formula: The field holding the next level's cost at level ``L``, in
            the calculator gadget's language. A row without one draws ``today``.
        max: The field holding the most levels.
        today: The part drawn while no level is typed (the cost to max).
        format: How a cost is written (``game``, ``full``, ``coins``, ``bits``);
            a ``Field`` where it differs by row.
        unit, note, prefix, lines, least: As ``T.costs`` takes them (``least`` is its ``from``).
    """

    kind = "costs"
    options = ("formula", "max", "today", "format", "unit", "note", "prefix", "lines", "least")

    def publish(self, read: Reader, row: Any, into: dict[str, Any]) -> None:
        super().publish(read, row, into)
        for name in ("formula", "max", "least"):
            found = self.settings.get(name)
            if isinstance(found, str):
                into[found] = said(read(row, found))

    def declaration(self, read: Reader, rows: Sequence[Any]) -> dict[str, Any]:
        out = super().declaration(read, rows)
        for name in ("formula", "max", "least"):
            if isinstance(self.settings.get(name), str):
                out[name] = {"field": self.settings[name]}
        return out


class Note(Part):
    """A column the notes page fills: empty until a ``TableNote`` sets it by the column's id."""

    kind = "note"

    def __init__(self, head: str | None = "Notes", id: str = "note", **kw: Any) -> None:  # noqa: A002
        super().__init__(head, None, id=id, **kw)


class List(Part):
    """Every entry of a list field, each drawn by ``each``, joined by ``sep``.

    ``List("Recipe", "costs", Item(field="item", quantity=Amount(field="quantity")),
    sep="<br>")``: an entry that is a record is read as a row of its own; a
    plain entry is the value ``each`` draws.
    """

    kind = "list"
    options = ("each", "sep")
    nested_rows = ("each",)

    def __init__(self, head: str | None, field: str, each: Part | type[Part], *, sep: str | Field = "<br>",
                 **kw: Any) -> None:
        each = each() if isinstance(each, type) else each
        super().__init__(head, field, each=each, sep=sep, **kw)
        self.each = each

    def publish(self, read: Reader, row: Any, into: dict[str, Any]) -> None:
        name = self.field or ""
        entries = self.value(row) if self.value is not None else read(row, name)
        published = [] if reads_fields(self.each) else [self.each.prepare(one) for one in entries_of(entries, name)]
        for entry in records_of(entries, name) if reads_fields(self.each) else []:
            record: dict[str, Any] = {}
            self.each.publish(entry_reader, entry, record)
            published.append(_entry(self.each, record))
        into[name] = published
        # The list's own options read per row (its sep, its before) are the row's,
        # not an entry's.
        self.publish_fields(read, row, into)
        self.publish_nested(read, row, into)


def _entry(each: Part, record: dict[str, Any]) -> Any:
    """An entry of a list or spread as the data page carries it: its value alone
    where ``each`` draws only its own field, with nothing inside it, the record
    otherwise. A template or a picture reads its arguments or its file's name
    from the record, and an empty value stays a record: a JSON null in a list
    cuts it short in Lua."""
    if (each.field and set(record) == {each.field} and record[each.field] is not None
            and each.kind not in ("template", "picture")
            and not list(each.parts()) and each.common.get("noted") is None):
        return record[each.field]
    return record


def reads_fields(part: Part) -> bool:
    """Whether a part, or one inside it, reads a field: an entry it draws is then a record."""
    return part.field is not None or any(reads_fields(one) for one in part.parts())


class Choose(Part):
    """A value drawn by the kind its row names: ``by`` a ``Field``, ``kinds`` each kind by name.

    For a table laid out across its rows (a row of chances, a row of costs),
    where each row's values are of one kind and the next row's of another.
    """

    kind = "choose"
    options = ("by", "kinds")


class LevelGroup(Part):
    """A level box named by the value (``T.levelGroup``), its ``body`` the parts it
    drives at the typed level; ``max`` its most level (a ``Field``), ``least`` its
    least, ``digits`` how many the box shows."""

    kind = "level_group"
    options = ("max", "least", "digits", "body")


class AtLevelBox(Part):
    """A box inside a cell computing each output at a typed level (``T.atLevel``):
    the value a record of its ``name``, ``label``, ``least`` level and ``outputs``
    (``[label, formula, format]``); nothing where the row has none."""

    kind = "at_level"


class Formula(Part):
    """A calculator field driven by the table's at-level box (``T.atLevel``): ``formula`` in
    the gadget's language, each ``{name}`` in it filled from the row's field of that name or
    else the table's value, and ``{box}`` the box's field. Until a number is typed the cell
    shows the row's own value, as an amount."""

    kind = "formula"
    options = ("formula",)


class Tiers(Part):
    """A slider over the row's tiers (a list of records), for the calculator gadget:
    ``slider`` (a ``Field``) names its fields, ``label`` is each tier's name, and
    each of ``picks`` (``[label, field]``) and ``amounts`` (``[label, field, rate
    field]``) a line under it at the chosen tier; an amount no tier gives is left out."""

    kind = "tiers"
    options = ("slider", "label", "picks", "amounts")


class Spread(Part):
    """One column per entry of a list field, headed by another list.

    ``Spread("costs", heads="odds", head=lambda odds: f"{odds * 100:g}%", each=Amount())``:
    the heads are read from the first row's ``odds`` and written by ``head``;
    a fixed list of heads is given as ``heads=[...]``, and heads worked out
    from every row (the longest list's) as a function of the rows. Column ids are the
    spread's id with the entry's number (``c1``, ``c2``). An entry that is a
    record is drawn as a row of its own by ``each``; ``trim=True`` leaves out
    the columns no drawn row fills (a tab with fewer slots than another).
    """

    kind = "spread"
    options = ("each",)
    nested_rows = ("each",)

    def __init__(self, field: str, *, heads: str | Sequence[Any] | Callable[[Sequence[Any]], Sequence[Any]],
                 each: Part | type[Part],
                 head: Callable[[Any], str] = str, id: str | None = None, **kw: Any) -> None:  # noqa: A002
        each = each() if isinstance(each, type) else each
        super().__init__(None, field, id=id or field, each=each, **kw)
        self.heads, self.head_of, self.each = heads, head, each

    def publish(self, read: Reader, row: Any, into: dict[str, Any]) -> None:
        name = self.field or ""
        found = self.value(row) if self.value is not None else read(row, name)
        if reads_fields(self.each):
            # An entry that is a record is drawn as a row of its own.
            records = []
            for entry in records_of(found, name):
                record: dict[str, Any] = {}
                self.each.publish(entry_reader, entry, record)
                records.append(_entry(self.each, record))
            into[name] = records
        else:
            into[name] = [self.each.prepare(one) for one in entries_of(found, name)]
            # Each entry is drawn with the row's options (a unit after it).
            self.each.publish_fields(read, row, into)
        self.publish_fields(read, row, into)
        self.publish_nested(read, row, into)

    def declaration(self, read: Reader, rows: Sequence[Any]) -> dict[str, Any]:
        out = super().declaration(read, rows)
        if isinstance(self.heads, str):
            listed = entries_of(read(rows[0], self.heads), self.heads) if rows else []
        elif callable(self.heads):
            listed = list(self.heads(rows))
        else:
            listed = list(self.heads)
        out["heads"] = [self.head_of(one) for one in listed]
        return out


#: The kinds by the names a subject writes them: ``col.amount("Max Level", "max_level")``.
plain, name, amount, number, chance, text = Plain, Name, Amount, Number, Chance, Text
base = base_fills
picture, link, tooltip, area, item, coins, bits, price = Picture, Link, Tooltip, Area, Item, Coins, Bits, Price
template, per_level, costs, note, list_of, spread = Template, PerLevel, Costs, Note, List, Spread
choose, level_group, tiers, at_level, formula = Choose, LevelGroup, Tiers, AtLevelBox, Formula

__all__ = [
    "Amount", "Area", "AtLevelBox", "Bits", "Chance", "Choose", "Coins", "Costs", "Field", "Formula", "Item", "LevelGroup",
    "Link", "List",
    "Name",
    "Note", "Noted", "Number", "Part", "PerLevel", "Picture", "Plain", "Price", "Spread", "Template", "Text",
    "Tiers", "Tooltip", "UnknownField", "said",
]
