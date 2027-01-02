"""One changed field as the cells a changelog row draws: its value, curve and quantity written for the wiki."""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from functools import cache

from idleonwikibot.core.diff.changelog.common import ABSENT, NO_FIELD, PATH
from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import changes, numbers, template
from idleonwikibot.core.wiki.changelog_page.curve_levels import level_line
from idleonwikibot.core.wiki.changelog_page.fills import entry_of, filled
from idleonwikibot.core.wiki.changelog_page.marking import marking
from idleonwikibot.core.wiki.history.shapes import text
from idleonwikibot.core.wiki.part import said, with_breaks
from idleonwikibot.core.wiki.readouts import without_phrases
from idleonwikibot.core.wiki.subject_drawings import is_drawn
from idleonwikibot.paths import LATEST_ROOT
from idleonwikibot.views.picture_index import PictureIndex, RowPicture

#: A field name that says its value may be a probability.
CHANCE_WORDS = re.compile(r"\b(chance|odds|probability|rate)\b", re.IGNORECASE)


#: A game id: letters, any number, and any letters after it (``GemQ20``,
#: ``EquipmentNametag13``, ``Ore1Bar``, ``PremiumGem``). One the item table does
#: not hold stays as written.
_ID = re.compile(r"^[A-Za-z]+\d*[A-Za-z]*$")


#: The field that holds an item, and an id in it that is not a name (``GemQ19``, ``RibbonBig16``).
ITEM, _KEY = "Item", re.compile(r"[A-Z][A-Za-z]*\d+[A-Za-z]*")

#: Phrases a screen fills from a save, cut from a text with the rest of their line.
READOUTS = ("Total Bonus",)


#: A yes or no as the differ writes it, and as a reader does.
FLAGS = {"True": "Yes", "False": "No"}

#: What the differ writes between the elements of a list.
LISTED = " · "

#: A bare number as the differ writes it, in full or in its own notation.
_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?(?:x10\^-?\d+)?$")


# ----------------------------------------------------------------------
# readable rows


#: A decimal carrying binary rounding digits (``0.35669999999999985``).
_LONG_DECIMAL = re.compile(r"(?<![\d.])(\d+)\.\d{7,}(?![\d.])")


def _short(found: re.Match[str]) -> str:
    """A long decimal to four figures below one, and to four places above it."""
    whole = found[1].lstrip("0")
    return numbers.figure(found[0], len(whole) + 4)


def _number(text: str) -> float | None:
    if not _NUMBER.match(text):
        return None
    mantissa, _, exponent = text.partition("x10^")
    return float(mantissa) * 10.0 ** int(exponent or 0)


def _qty_filled(text: str, qty: str) -> str:
    if text in ("", ABSENT) or qty in ("", ABSENT):
        return text
    return text.replace("{", qty).replace("}", qty)


def _merged(lines: list[FieldLine], old: Json, new: Json) -> list[FieldLine]:
    """``<X> qty`` into ``<X>``, ``<X> mantissa`` with ``<X> exponent``."""
    by = {one.label: one for one in lines}
    out: list[FieldLine] = []
    for one in lines:
        if one.label.endswith(" qty") and one.label[: -len(" qty")] in by:
            continue
        if one.label.endswith(" exponent") and f"{one.label[: -len(' exponent')]} mantissa" in by:
            continue
        qty = by.get(f"{one.label} qty")
        if qty is not None:
            one = replace(
                one,
                before=_qty_filled(one.before, qty.before),
                after=_qty_filled(one.after, qty.after),
            )
        if one.label.endswith(" mantissa"):
            head = one.label[: -len(" mantissa")]
            one = replace(
                one,
                label=head,
                before=ABSENT if one.before == ABSENT else _power(head, old),
                after=ABSENT if one.after == ABSENT else _power(head, new),
            )
        out.append(one)
    return out


def _power(head: str, row: Json) -> str:
    """``<head> mantissa`` times ten to ``<head> exponent``, read from a whole row."""
    if not isinstance(row, dict):
        return ABSENT
    values = {words(key): value for key, value in row.items()}
    mantissa, exponent = values.get(f"{head} mantissa"), values.get(f"{head} exponent")
    if not isinstance(mantissa, (int, float)) or not isinstance(exponent, (int, float)):
        return ABSENT
    return f"{mantissa}x10^{int(exponent)}"


@cache
def newest_names(repository: str) -> Mapping[str, str]:
    """Names by id from the newest export: a comparison keeps only the rows it read."""
    found: dict[str, str] = {}
    for path in LATEST_ROOT.glob(f"repo/*/{repository}.json"):
        rows = json.loads(path.read_text(encoding="utf-8"))
        found |= {key: row["displayName"] for key, row in rows.items() if row.get("displayName")}
    return found


#: An item drawn by the id a comparison could not name.
_ITEM_ID = re.compile(r"(?<=\{\{ItemDisplay\|)\w+(?=[|}])")


def _known_item(said: re.Match[str]) -> str:
    return newest_names("ItemRepo").get(said[0], said[0])


def _spelled_out(value: object) -> str:
    """A structured value in words, leaving out what it does not hold."""
    if isinstance(value, dict):
        named = ((words(str(key)).lower(), _spelled_out(one)) for key, one in value.items())
        return ", ".join(f"{key} {one}" if one[0] != "(" else f"{key}: {one}" for key, one in named if one)
    if isinstance(value, list):
        return "; ".join(f"({one})" for one in map(_spelled_out, value) if one)
    return "" if value is None else str(value)


def structured(value: str) -> str | None:
    """``value`` in words where it is a structured value's JSON, else ``None``."""
    if not value.startswith(('{"', '[{', "[]", "{}")):
        return None
    try:
        return _spelled_out(json.loads(value))
    except json.JSONDecodeError:
        return None


@dataclass
class Cells:
    """How one repository's values are written, and the fields left undecided."""

    repository: str
    undecided: set[str] = field(default_factory=set)
    #: The newer build's data artefact, for a name rule naming another
    #: repository's row and for a row's place in its repository.
    export: Mapping[str, Json] = field(default_factory=dict)
    #: The build's picture index; ``None`` draws no pictures.
    pictures: PictureIndex | None = None
    #: The newer build's names, for an item a value names by its id.
    names: Names = UNRESOLVED
    #: True while drawing a row whose text carries its curve's fill, so the
    #: curve's own fields would only repeat it.
    curve_shown: bool = False
    #: True while drawing a row both builds hold, whose fields drawn alike on both sides did not change.
    changed: bool = False
    #: The older and the newer build, by label: a cost is worked out by its own build's rule.
    builds: tuple[str, str] = ("", "")
    #: The place, in the newer build's table, of the row being drawn; ``None`` for one only the older build holds.
    place: int | None = None

    def item_name(self, internal: str) -> str:
        """An item's name on the newer build, else on the newest export, else its id."""
        name = self.names.item_name(internal)
        return newest_names("ItemRepo").get(internal, internal) if name == internal else name

    def picture(self, key: str, row: Json, name: str) -> RowPicture:
        """The row's picture on the wiki, or none: a name already drawn keeps its drawing."""
        if self.pictures is None or is_drawn(name):
            return RowPicture()
        return self.pictures.of(self.repository, key) or self.pictures.named(self.repository, name)

    def _items(self, value: str) -> list[str]:
        """A list of items by their ids (``1) EquipmentHats1 · 2) EquipmentShirts1``), each drawn by its name, or
        none where one is no item the build or the newest export names."""
        ids = [one.partition(") ")[2] for one in value.split(LISTED)] if value.startswith("1) ") else []
        names = [self.item_name(one) if _ID.match(one) else one for one in ids]
        return [template.inline("ItemDisplay", name) for name in names] if all(map(str.__ne__, names, ids)) else []

    def _named_monster(self, internal: str) -> str:
        """A monster's name on the newer build, else on the newest export, else its id."""
        rows = next((v for k, v in self.export.items() if k.rpartition("/")[2] == "EnemyRepo"), None)
        row = rows.get(internal) if isinstance(rows, dict) else None
        name = row.get("displayName") if isinstance(row, dict) else None
        return name if isinstance(name, str) and name else newest_names("EnemyRepo").get(internal, internal)

    def side(self, value: str, line: FieldLine, which: int, row: Json) -> str:
        """One side of a line as wikitext, or ``""`` for a side that does not exist."""
        said_whole = structured(value)
        written = self._written(value, line, which, row) if said_whole is None else said_whole
        return _ITEM_ID.sub(_known_item, _LONG_DECIMAL.sub(_short, written))

    def _written(self, value: str, line: FieldLine, which: int, row: Json) -> str:
        if value in (ABSENT, NO_FIELD, ""):
            return ""
        # A value said whole (a curve's own sentence) is already notation: its
        # braces are not the game text's marks.
        if not (line.subject and line.subject[which] is not None):
            value = filled(value, row)
        leaf = line.label.rpartition(PATH)[2] or line.label
        if marking().monster(self.repository, leaf):
            return self._named_monster(value)
        if marking().spelled(self.repository, leaf):
            return words(value)
        if _number(value) is None:
            item = self.names.item_name(value) if _ID.match(value) else value
            if item != value:
                return f"{{{{ItemDisplay|{item}}}}}"
            if leaf == ITEM and _KEY.fullmatch(value):
                return ""  # an id no build names: the row's own name says the thing
            if items := self._items(value):
                return "<br>".join(items)
            value = with_breaks(without_phrases(str(said(value)), READOUTS))
        if value in FLAGS:
            return FLAGS[value]
        if marking().from_zero(self.repository, leaf) and value.isdigit():
            return str(int(value) + 1)
        shown = changes._shown(value, line.subject[which], self.repository, line.label)
        if shown != value or _number(value) is None:
            return shown
        if (self.repository, leaf) in numbers.choices():
            return shown
        if CHANCE_WORDS.search(leaf):
            self.undecided.add(f"{self.repository}.{leaf}")
            return value
        try:
            return f"{{{{Numdisplay|{numbers.positional(value)}}}}}"
        except numbers.Unwritable:
            return value


def _field(line: FieldLine, cells: Cells, rule: Mapping[str, Json], old: Json, new: Json) -> dict[str, Json] | None:
    label = line.label.rpartition(PATH)[2] if PATH in line.label else line.label
    if marking().hides(cells.repository, label) or (cells.curve_shown and label.lower().endswith("curve")):
        return None
    renames = rule.get("rename")
    label = text(renames, label) or label if isinstance(renames, dict) else label
    if line.note:
        return {"label": label, "note": True}
    if line.inside:
        was, now = entry_of(old, label), entry_of(new, label)
        inside = _fields(list(line.inside), cells, rule, was, now)
        if inside and cells.changed and now is not new and (levels := level_line(was, now)) is not None:
            inside.append(levels)
        return {"label": label, "inside": list(inside)} if inside else None
    out: dict[str, Json] = {"label": label}
    old_value = "" if marking().sentinel(line.before) else line.before
    new_value = "" if marking().empty(line.after) else line.after
    before, after = cells.side(old_value, line, 0, old), cells.side(new_value, line, 1, new)
    if cells.changed and before and before == after:
        return None
    if before:
        out["before"] = before
    if after:
        out["after"] = after
    return out if before or after else None


def _fields(lines: list[FieldLine], cells: Cells, rule: Mapping[str, Json], old: Json, new: Json) -> list[dict[str, Json]]:
    return [
        one
        for line in _merged(lines, old, new)
        if (one := _field(line, cells, rule, old, new)) is not None
    ]
