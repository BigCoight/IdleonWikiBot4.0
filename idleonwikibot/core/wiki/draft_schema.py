"""What a drafted column and a drafted table may say: every kind's options, typed.

A kind's ``options`` (``columns.py``) name what it publishes and nothing about
what each holds, so a form cannot be drawn from them. This module types each
one, for the subject builder's form and for :mod:`core.wiki.subject_draft`,
which decodes a draft's JSON by these types and writes the Python from them.

**Every kind the guide lists is here, and a test holds it to the registry**: a
kind added to ``columns.py`` without its line here fails, so the form never
silently lacks one. What a draft cannot say is what only Python can: a
function (a heading worked out from the rows, ``value=``, a picture rule that
is a function, ``Spread``'s ``head=``). A subject that needs one is written
first and given the method by hand.

The option types:

- ``text``, ``bool``, ``int``, ``number``: a value as it stands.
- ``field``: the name of a row's field (or a subject method), as a string.
- ``value``: a value written once, or ``{"field": name}`` read from each row
  (``Field``).
- ``target``: a ``value``, or ``{"noted": arg, ...}`` read from the row's note
  (``Noted``).
- ``noted``: a ``Noted`` only.
- ``part``, ``parts``: one drafted column, or a list of them, drawn inside this one.
- ``part_map``: a mark or a name to a drafted column or a text (a text's
  ``fill``, ``Choose``'s ``kinds``).
- ``texts``, ``rows``, ``text_map``: a list of texts, a list of lists of
  texts, a mapping of text to text.
- ``heads``: a field naming the first row's list of heads, or the heads as a list.
- ``record``: one of the table's helper records (``Group``, ``Tabs``, ...),
  its fields by name.
"""

from __future__ import annotations

import builtins
import dataclasses
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.table import (
    AtLevel,
    Group,
    Highlight,
    Notes,
    PageInput,
    Sections,
    Tabs,
)

#: The option types a draft's JSON may hold; ``record`` names its class besides.
TYPES = frozenset({
    "text", "bool", "int", "number", "field", "value", "target", "noted",
    "part", "parts", "part_map", "texts", "rows", "text_map", "heads", "record",
})


@dataclass(frozen=True)
class Option:
    """One option a kind or a table takes: its type and what it does."""

    type: str
    doc: str
    #: The helper record, for a ``record``.
    record: builtins.type | None = None
    #: The kind cannot be made without it (a picture's ``file``).
    required: bool = False

    def __post_init__(self) -> None:
        if self.type not in TYPES:
            raise ValueError(f"no option type {self.type!r}")


@dataclass(frozen=True)
class Kind:
    """A column kind as a draft names it: ``col.<name>``, and its options."""

    name: str
    options: dict[str, Option] = field(default_factory=dict)
    #: Whether it reads a field (a picture and a note do not).
    reads: bool = True
    #: Whether it takes a heading (a spread heads its own columns).
    heads: bool = True

    @property
    def part(self) -> type[Part]:
        made: type[Part] = getattr(col, self.name)
        return made

    @property
    def doc(self) -> str:
        """The kind's own docstring, first paragraph: one place says what it draws."""
        return (self.part.__doc__ or "").strip().split("\n\n")[0].replace("\n", " ")


def _o(kind: str, doc: str, **more: Any) -> Option:
    return Option(kind, doc, **more)


#: The options every kind takes (``Part.__init__``), ``value`` aside: a function.
COMMON: dict[str, Option] = {
    "id": _o("text", "The column's id, which notes name; the field by default."),
    "before": _o("value", "Words before the value."),
    "after": _o("value", "Words after the value (a unit)."),
    "bold": _o("bool", "The value in bold."),
    "italic": _o("bool", "The value in italics."),
    "small": _o("bool", "The value small."),
    "empty": _o("text", "What a cell with no value draws; \"\" for nothing."),
    "role": _o("text", "T.draw's role for the column (image, name)."),
    "chip": _o("text", "Where a card puts it: big or small."),
    "align": _o("text", "The cell's alignment."),
    "cell": _o("value", "Attributes on each of the column's cells."),
    "noted": _o("noted", "A note argument standing for the value where the note sets it."),
    "trim": _o("bool", "Left out where no drawn row fills it."),
    "may_be_blank": _o("text", "Why it may hold nothing in any row on some days; kept all the same."),
    "then": _o("parts", "Parts drawn straight after it."),
    "under": _o("parts", "Parts on lines below it."),
}

#: Every kind, in the guide's order, by the name a subject writes it.
KINDS: dict[str, Kind] = {one.name: one for one in (
    Kind("plain"),
    Kind("name"),
    Kind("amount", {"whole": _o("bool", "Rounded to a whole number first.")}),
    Kind("number", {
        "format": _o("text", "A Lua format: %.2f."),
        "commas": _o("bool", "Written in full with separators: an exact price."),
        "scale": _o("number", "Written times this."),
        "offset": _o("number", "Written plus this, after the scale."),
    }),
    Kind("chance", {"zero": _o("text", "What a chance of 0 draws instead of a dash.")}),
    Kind("text", {
        "fill": _o("part_map", "Each mark ({, }, #) to the part that fills it."),
        "costs": _o("part", "A costs part drawn straight after the text."),
        "without_totals": _o("bool", "Without the lines reporting the player's running total."),
        "screen": _o("text", "The screen that writes the text, whose glyphs are drawn."),
        "marks": _o("text", "Further characters the screen fills."),
        "bold_fills": _o("bool", "Each fill in bold."),
        "autolink": _o("text", "true to link the terms Module:Autolink knows; before for the game's words only."),
    }),
    Kind("picture", {
        "file": _o("text", "The file name, a rule over the row's fields: Gem {index}.png.", required=True),
        "size": _o("int", "Its width in pixels."),
        "link": _o("value", "Where it links: a page, or a field naming one."),
        "name": _o("field", "A field drawn after the picture, as text."),
        "sep": _o("text", "Between the picture and the name."),
        "name_link": _o("bool", "Link the name to its page."),
        "params": _o("text", "Further [[File:]] parameters."),
        "if_exists": _o("bool", "Drawn only where the file is on the wiki."),
    }, reads=False),
    Kind("link", {
        "to": _o("target", "The page linked; the value's own page by default."),
        "if_exists": _o("bool", "Unlinked where the page does not exist."),
    }),
    Kind("tooltip", {
        "hover": _o("value", "The text shown on hover."),
        "to": _o("target", "The page linked."),
    }),
    Kind("area"),
    Kind("item", {"quantity": _o("part", "A part written before the item (1x).")}),
    Kind("coins", {"format": _o("text", "How the number is written: %.0f for a whole sum.")}),
    Kind("bits"),
    Kind("price", {"currency": _o("value", "The currency, a field naming it on each row.")}),
    Kind("template", {
        "template": _o("text", "The template's name: ClassIcon.", required=True),
        "args": _o("texts", "Its unnamed arguments, each a rule over the row's fields."),
        "named": _o("text_map", "Its named arguments, each a rule over the row's fields."),
    }),
    Kind("per_level", {
        "form": _o("text", "The mark it stands for: value, multi, up."),
        "scale": _o("number", "A number per level multiplied by this first."),
    }),
    Kind("costs", {
        "formula": _o("field", "The field holding the next level's cost at level L."),
        "max": _o("field", "The field holding the most levels."),
        "today": _o("part", "The part drawn while no level is typed."),
        "format": _o("value", "game, full, coins or bits."),
        "unit": _o("value", "The cost's unit."),
        "note": _o("text", "As T.costs takes it."),
        "prefix": _o("text", "As T.costs takes it."),
        "lines": _o("text", "As T.costs takes it."),
        "least": _o("field", "The field holding the least level (T.costs's from)."),
    }),
    Kind("note", reads=False),
    Kind("list_of", {
        "each": _o("part", "How each entry is drawn; a record's fields by name.", required=True),
        "sep": _o("value", "Between entries: <br> by default."),
    }),
    Kind("spread", {
        "heads": _o("heads", "A field of the first row listing the heads, or the heads.", required=True),
        "each": _o("part", "How each entry is drawn.", required=True),
    }, heads=False),
    Kind("choose", {
        "by": _o("value", "The field naming each row's kind."),
        "kinds": _o("part_map", "Each kind's name to its part."),
    }),
    Kind("level_group", {
        "max": _o("value", "Its most level, a field."),
        "least": _o("value", "Its least level."),
        "digits": _o("int", "How many digits the box shows."),
        "body": _o("parts", "The parts it drives at the typed level."),
    }),
    Kind("tiers", {
        "slider": _o("value", "The field naming the slider's fields."),
        "label": _o("text", "Each tier's name."),
        "picks": _o("rows", "[label, field] lines at the chosen tier."),
        "amounts": _o("rows", "[label, field, rate field] lines at the chosen tier."),
    }),
    Kind("at_level"),
    Kind("formula", {
        "formula": _o("text", "The calculator formula: {field} from the row or the table's values, {box} the box."),
    }),
)}

#: The table options a draft may set, as ``Table`` takes them. What only Python
#: says (``fields``, ``files``, ``computed``, ``records``, ``values``, the
#: pictures lists, a function intro or footer) is left to the written file.
TABLE: dict[str, Option] = {
    "caption": _o("text", "The title; {field} from the first row drawn."),
    "caption_anchor": _o("bool", "An article's caption is also an anchor."),
    "form": _o("text", "table, upgrade, numbers or text, over the content's choice."),
    "collapsible": _o("bool", "The table folds."),
    "collapsed": _o("bool", "The table starts folded."),
    "sortable": _o("bool", "The table sorts."),
    "filters": _o("texts", "Fields an article keeps rows by: type=ATTACK."),
    "range": _o("field", "The field from= and to= read."),
    "notes": _o("record", "Another notes page, or a note template.", record=Notes),
    "max_level": _o("field", "The field bounding a row's level box."),
    "min_level": _o("field", "The field holding its least level."),
    "level": _o("bool", "Level boxes drawn (true by default)."),
    "digits": _o("int", "How many digits a level box shows."),
    "placeholder": _o("text", "What a level box says it counts: Qty, Lv."),
    "title": _o("text", "The column that titles a card."),
    "per_row": _o("int", "Entries side by side."),
    "group": _o("record", "A heading row before each run of rows sharing a field.", record=Group),
    "head": _o("bool", "A heading row (true by default)."),
    "head_rows": _o("texts", "Heading rows written as they stand, with head off."),
    "last_row": _o("noted", "A row under the data rows, written from a note."),
    "tabs": _o("record", "One table per value of a field, as tabs.", record=Tabs),
    "sections": _o("record", "One table per value, each under a heading.", record=Sections),
    "template": _o("text", "Each row a call of this template."),
    "row_sep": _o("text", "Between template calls."),
    "after_tables": _o("texts", "The subject's tables drawn after this one."),
    "after_sep": _o("text", "Between this table and those after it."),
    "skip_empty": _o("bool", "Nothing where the call keeps no row."),
    "around_sep": _o("text", "Between the table and its intro or footer."),
    "at_level": _o("record", "A box over the table computing each output at a typed N.", record=AtLevel),
    "page_input": _o("record", "A number box over the table the cost formulas read.", record=PageInput),
    "intro": _o("text", "Wikitext before the table."),
    "footer": _o("text", "Wikitext after the table."),
    "footer_form": _o("text", "small or lines; italic by default."),
    "classes": _o("text", "Further classes."),
    "class_name": _o("text", "The classes as written."),
    "highlight": _o("record", "Each row's attributes, by a field's value.", record=Highlight),
    "across": _o("int", "As T.draw takes it."),
    "wide": _o("bool", "As T.draw takes it."),
    "style": _o("text", "As T.draw takes it."),
    "attrs": _o("text", "As T.draw takes it."),
}


def options_of(kind: str) -> dict[str, Option]:
    """Every option a kind takes, its own first.

    Raises:
        KeyError: Naming the kinds there are, for a kind there is not.
    """
    if kind not in KINDS:
        raise KeyError(f"no column kind {kind!r}; the kinds are {', '.join(KINDS)}")
    return {**KINDS[kind].options, **COMMON}


def schema() -> dict[str, Any]:
    """The kinds and the table options as the builder's form reads them (JSON)."""

    def shown(option: Option) -> dict[str, Any]:
        out: dict[str, Any] = {"type": option.type, "doc": option.doc, "required": option.required}
        if option.record is not None:
            out["record"] = option.record.__name__
            out["fields"] = [one.name for one in dataclasses.fields(option.record)]
        return out

    return {
        "kinds": {name: {"doc": one.doc, "reads": one.reads, "heads": one.heads,
                         "options": {k: shown(v) for k, v in one.options.items()}}
                  for name, one in KINDS.items()},
        "common": {k: shown(v) for k, v in COMMON.items()},
        "table": {k: shown(v) for k, v in TABLE.items()},
    }


__all__ = ["COMMON", "KINDS", "TABLE", "TYPES", "Kind", "Option", "options_of", "schema"]
