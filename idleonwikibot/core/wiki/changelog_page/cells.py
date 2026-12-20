"""One changed field as the cells a changelog row draws: its value, curve and quantity written for the wiki."""

from __future__ import annotations

import re
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from typing import Any

from idleonwikibot.core.diff.changelog.common import ABSENT, PATH
from idleonwikibot.core.diff.changelog.pages import FieldLine
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.wiki import changes, curves, numbers
from idleonwikibot.core.wiki.changelog_page.marking import marking
from idleonwikibot.core.wiki.part import said, with_breaks
from idleonwikibot.core.wiki.readouts import without_phrases
from idleonwikibot.core.wiki.subject_drawings import is_drawn
from idleonwikibot.views.picture_index import PictureIndex, RowPicture

#: A field name that says its value may be a probability.
CHANCE_WORDS = re.compile(r"\b(chance|odds|probability|rate)\b", re.IGNORECASE)


#: A game id: letters, any number, and any letters after it (``GemQ20``,
#: ``EquipmentNametag13``, ``Ore1Bar``, ``PremiumGem``). One the item table does
#: not hold stays as written.
_ID = re.compile(r"^[A-Za-z]+\d*[A-Za-z]*$")


#: Phrases a screen fills from a save, cut from a text with the rest of their line.
READOUTS = ("Total Bonus",)


#: A bare number as the differ writes it, in full or in its own notation.
_NUMBER = re.compile(r"^-?\d+(?:\.\d+)?(?:x10\^-?\d+)?$")


# ----------------------------------------------------------------------
# readable rows


def _number(text: str) -> float | None:
    if not _NUMBER.match(text):
        return None
    mantissa, _, exponent = text.partition("x10^")
    return float(mantissa) * 10.0 ** int(exponent or 0)


#: Fields a row holds its bonus a level in, where it holds no curve.
PER_LEVEL = ("bonusPerLevel", "perLevel")


def _curve(row: Json) -> curves.PerLevel | None:
    """The row's one bonus curve, or ``None`` where it has none or several.

    A row with no curve but a bonus a level (``bonusPerLevel``) has the curve that adds it.
    """
    if not isinstance(row, dict):
        return None
    found = [
        value
        for value in row.values()
        if isinstance(value, dict) and value.get("kind") in curves.CURVES
    ]
    found += [
        inner
        for value in row.values()
        if isinstance(value, dict)
        for inner in value.values()
        if isinstance(inner, dict) and inner.get("kind") in curves.CURVES and inner not in found
    ]
    if not found:
        per = next((value for one in PER_LEVEL if isinstance(value := row.get(one), int | float)), None)
        return None if not isinstance(per, int | float) or isinstance(per, bool) else curves.curve("add", per=per)
    return curves.PerLevel.from_entry(found[0]) if len(found) == 1 else None


def filled(text: str, row: Any) -> str:
    """A game text with its marks filled from the row's bonus curve, or as it is.

    ``{`` is the value and ``}`` the multiplier the value makes; both are written
    in the per-level notation (``{2 per level}``, ``{1 + 0.02 per level}``).
    """
    if "{" not in text and "}" not in text:
        return text
    one = _curve(row)
    if one is None:
        return text
    try:
        value, multi = curves.curve_text(one), curves.curve_text(one, "multi")
    except (KeyError, ValueError):
        return text
    out = []
    for char in text:
        out.append(value if char == "{" else multi if char == "}" else char)
    return "".join(out)


def _qty_filled(text: str, qty: str) -> str:
    if text in ("", ABSENT) or qty in ("", ABSENT):
        return text
    return text.replace("{", qty).replace("}", qty)


def _merged(lines: list[FieldLine], old: Any, new: Any) -> list[FieldLine]:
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
                before=_power(head, old),
                after=_power(head, new),
            )
        out.append(one)
    return out


def _power(head: str, row: Any) -> str:
    """``<head> mantissa`` times ten to ``<head> exponent``, read from a whole row."""
    if not isinstance(row, dict):
        return ABSENT
    values = {words(key): value for key, value in row.items()}
    mantissa, exponent = values.get(f"{head} mantissa"), values.get(f"{head} exponent")
    if not isinstance(mantissa, (int, float)) or not isinstance(exponent, (int, float)):
        return ABSENT
    return f"{mantissa}x10^{int(exponent)}"


@dataclass
class Cells:
    """How one repository's values are written, and the fields left undecided."""

    repository: str
    undecided: set[str] = field(default_factory=set)
    #: The newer build's data artefact, for a name rule naming another
    #: repository's row and for a row's place in its repository.
    export: Mapping[str, Any] = field(default_factory=dict)
    #: The build's picture index; ``None`` draws no pictures.
    pictures: PictureIndex | None = None
    #: The newer build's names, for an item a value names by its id.
    names: Names = UNRESOLVED
    #: True while drawing a row whose text carries its curve's fill, so the
    #: curve's own fields would only repeat it.
    curve_shown: bool = False

    def picture(self, key: str, row: Any, name: str) -> RowPicture:
        """The row's picture on the wiki, or none: a name already drawn keeps its drawing."""
        if self.pictures is None or is_drawn(name):
            return RowPicture()
        return self.pictures.of(self.repository, key) or self.pictures.named(self.repository, name)

    def side(self, value: str, line: FieldLine, which: int, row: Any) -> str:
        """One side of a line as wikitext, or ``""`` for a side that does not exist."""
        if value == ABSENT or value == "":
            return ""
        # A value said whole (a curve's own sentence) is already notation: its
        # braces are not the game text's marks.
        if not (line.subject and line.subject[which] is not None):
            value = filled(value, row)
        if _number(value) is None:
            item = self.names.item_name(value) if _ID.match(value) else value
            if item != value:
                return f"{{{{ItemDisplay|{item}}}}}"
            value = with_breaks(without_phrases(str(said(value)), READOUTS))
        shown = changes._shown(value, line.subject[which], self.repository, line.label)
        if shown != value or _number(value) is None:
            return shown
        leaf = line.label.rpartition(PATH)[2] or line.label
        if (self.repository, leaf) in numbers.choices():
            return shown
        if CHANCE_WORDS.search(leaf):
            self.undecided.add(f"{self.repository}.{leaf}")
            return value
        try:
            return f"{{{{Numdisplay|{numbers.positional(value)}}}}}"
        except numbers.Unwritable:
            return value


def _field(line: FieldLine, cells: Cells, rule: Mapping[str, Any], old: Any, new: Any) -> dict[str, Any] | None:
    label = line.label.rpartition(PATH)[2] if PATH in line.label else line.label
    if marking().hides(cells.repository, label) or (cells.curve_shown and label.lower().endswith("curve")):
        return None
    label = rule.get("rename", {}).get(label, label)
    if line.note:
        return {"label": label, "note": True}
    if line.inside:
        inside = _fields(list(line.inside), cells, rule, old, new)
        return {"label": label, "inside": inside} if inside else None
    out: dict[str, Any] = {"label": label}
    old_value = "" if marking().sentinel(line.before) else line.before
    before, after = cells.side(old_value, line, 0, old), cells.side(line.after, line, 1, new)
    if before:
        out["before"] = before
    if after:
        out["after"] = after
    return out if before or after else None


def _fields(lines: list[FieldLine], cells: Cells, rule: Mapping[str, Any], old: Any, new: Any) -> list[dict[str, Any]]:
    return [
        one
        for line in _merged(lines, old, new)
        if (one := _field(line, cells, rule, old, new)) is not None
    ]
