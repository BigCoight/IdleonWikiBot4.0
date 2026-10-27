"""How an event box's contents are written: its items, amounts, shapes and counts."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.numbers import exact, figure
from idleonwikibot.subjects._core.shared import chance_text


def box_item(name: str) -> str:
    return "{{ItemDisplay|" + name + "}}"


def _amount_text(value: float) -> str:
    """An amount in running text, as {{Numdisplay}} draws it."""
    return "{{Numdisplay|" + f"{value:.10f}".rstrip("0").rstrip(".") + "}}"


def ordinal(number: int) -> str:
    """``1st``, ``2nd``, ``11th``, ``23rd``."""
    if 11 <= number % 100 <= 13:
        return f"{number}th"
    return f"{number}" + {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")


def _listed(items: list[str], conjunction: str) -> str:
    """``a``, ``a or b``, ``a, b or c``."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + f" {conjunction} " + items[-1]


def box_shape(entry: dict[str, Any]) -> dict[str, Any]:
    """An amount's fields for ``AMOUNT``."""
    if entry.get("computed"):
        return {"amount_kind": "varies", "quantity": None, "low": None, "high": None}
    if entry.get("low") is not None:
        return {"amount_kind": "range", "quantity": None, "low": entry["low"], "high": entry["high"]}
    return {"amount_kind": "one", "quantity": entry.get("quantity"), "low": None, "high": None}


def _shape_text(entry: dict[str, Any]) -> str:
    if entry.get("computed"):
        return "Varies"
    if entry.get("low") is not None:
        return f"{_amount_text(entry['low'])}&ndash;{_amount_text(entry['high'])}"
    return _amount_text(entry["quantity"])


def counts(band: dict[str, Any]) -> str:
    """A band of box counts: "Boxes 1st&ndash;150th", "After the 400th"."""
    parts = []
    for span in band["counts"]:
        if span.get("after") is not None:
            parts.append(f"after the {ordinal(span['after'])}")
        elif span.get("to") is None:
            parts.append(f"{ordinal(span['from'])} on")
        elif span["to"] == span["from"]:
            parts.append(ordinal(span["from"]))
        else:
            parts.append(f"{ordinal(span['from'])}&ndash;{ordinal(span['to'])}")
    text = ", ".join(parts)
    return text[:1].upper() + text[1:]


def formula(stat: dict[str, Any]) -> str:
    """``floor(add + mul x level^power)`` as a page writes it, the level being the character's."""
    text = f"level<sup>{figure(stat['power'], 14)}</sup>"
    if stat.get("mul") and stat["mul"] != 1:
        text = f"{figure(stat['mul'], 14)} &times; {text}"
    if stat.get("add") and stat["add"] != 0:
        text = f"{_amount_text(stat['add'])} + {text}"
    return f"&lfloor;{text}&rfloor;"


def box_lines(box: dict[str, Any]) -> list[str]:
    """What a box states beside its tables: each milestone prize, where it cannot
    be opened, a once-per-account prize, an override roll, and a replacing prize."""
    out = []
    for milestone in box["milestones"]:
        given = ", ".join(box_item(one["name"]) for one in milestone["items"])
        at = (ordinal(milestone["from"]) if milestone["to"] == milestone["from"] else
              ordinal(milestone["from"]) + ("" if milestone["once"] else f"&ndash;{ordinal(milestone['to'])}"))
        out.append(f"The {at} {box_item(box['box'])} opened gives {given} in place of the roll"
                   + (", once." if milestone["once"] else "."))
    if box.get("notOpened"):
        out.append(f"Can't be opened {_listed(box['notOpened'], 'or')}.")
    for once in box.get("oncePerAccount", []):
        items = [box_item(one["name"]) for one in once["items"]]
        out.append(f"The first {box_item(box['box'])} opened" + (" while the event runs" if box.get("onceWhileEvent") else "")
                   + f" gives {_shape_text(once)} of " + ("one of " + ", ".join(items) if len(items) > 1 else items[0])
                   + " instead, once per account.")
    if box.get("override"):
        override = box["override"]
        out.append(f"1 in {exact(override['oneIn'])} opened becomes a {box_item(override['name'])} instead.")
    rare = box.get("rare")
    if rare:
        out.append(f"{box_item(rare['name'])} replaces the roll on every {ordinal(rare['every'])} {box_item(box['box'])} "
                   f"opened while fewer than {exact(rare['below'])} have been, and on 1 in {exact(rare['oneIn'])} of "
                   f"the others, with the chance below. Winning it adds {exact(rare['adds'])} to the count, after "
                   f"which it comes with a chance of {chance_text(rare['afterWon'])} per box.")
    return out
