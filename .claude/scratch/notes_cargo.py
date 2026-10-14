"""The notes check's Cargo test: each Cargo note template's value against the data page its table draws.

A Cargo note is stored by its page's save, so emptying the notes page in a render (the drawn test)
does not reach it. This test reads the values from the page text and compares them with the
published data instead:

- **TalentNote** (`Module:Talent/data.json`): a ``max`` where the data gives the talent's highest level
  (``maxLevel``, ``capBase`` or ``capFrom``); a ``source`` whose numbers are all the levels of the
  talent's books; a ``note`` stating a step ("every N levels/points") the talent's ``intervalAdd``
  scaling holds or differs from, a duration its ``buff`` holds or differs from, a pick chance its
  ``casts`` hold or differ from, a cap its ``bounds`` hold, or a log10 scaling its ``screenTotal``
  holds.
- **TomeNote** (`Module:Tome/data.json`): a ``display`` with no link or template whose words are the
  Tome line's own name or a rewording of it.

Each flagged value names the test ``cargo`` and why. Read-only.
"""

from __future__ import annotations

import difflib
import json
import re
from typing import Any

from idleonwikibot.core.wiki.client import Wiki

#: Markup that makes a value the wiki's: a link, a template, HTML.
MARKUP = re.compile(r"\[\[|\{\{|<\w|'''|''")
STEP = re.compile(r"every (\d+) (?:levels|points|lvls?)", re.I)
DURATION = re.compile(r"lasts? for (\d+(?:\.\d+)?) (seconds|minutes)", re.I)
CHANCE = re.compile(r"(\d+(?:\.\d+)?)% chance for (\w+)", re.I)
CAP = re.compile(r"capped at (\d+(?:\.\d+)?)%|hidden cap (?:of|at) (?:talent level )?(\d+(?:\.\d+)?)", re.I)
LOG10 = re.compile(r"log10", re.I)


def _plain(text: str) -> str:
    text = re.sub(r"<[^>]+>|'''|''", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def _numbers(text: str) -> set[float]:
    return {float(one) for one in re.findall(r"(?<![\w.])\d+(?:\.\d+)?", text)}


def _steps(row: dict[str, Any]) -> set[float]:
    return {float(row[per]) for form, per in (("form1", "x2"), ("form2", "y2"))
            if row.get(form) == "intervalAdd" and row.get(per)}


def talent_flags(value: dict[str, Any], row: dict[str, Any] | None) -> str | None:
    """Why a TalentNote value states or contradicts the talent's data, or None."""
    if row is None:
        return None
    said = _plain(value["value"])
    field = value["field"]
    if field == "max":
        if any(key in row for key in ("maxLevel", "capBase", "capFrom")):
            return "the data gives the talent's highest level"
        return None
    if field == "source":
        levels = {float(level) for book in row.get("books", []) for level in (book.get("low"), book.get("high"),
                                                                            book.get("dream")) if level is not None}
        numbers = _numbers(said)
        if numbers and numbers <= levels:
            return "its levels are the talent's books'"
        return None
    steps = _steps(row)
    for one in STEP.findall(said):
        if steps:
            return ("it states the step the talent's scaling holds" if float(one) in steps
                    else f"its step ({one}) differs from the talent's scaling ({sorted(steps)})")
    buff = row.get("buff") or {}
    for amount, unit in DURATION.findall(said):
        if "seconds" in buff:
            seconds = float(amount) * (60 if unit.lower().startswith("minute") else 1)
            return ("it states the buff's time" if seconds == float(buff["seconds"])
                    else f"its time ({seconds:g} s) differs from the buff's ({buff['seconds']} s)")
    casts = {str(one["talent"]).split()[-1].lower(): float(one["chance"]) * 100 for one in row.get("casts", [])}
    for chance, name in CHANCE.findall(said):
        if casts:
            found = casts.get(name.lower())
            return ("it states the casts' chances" if found is not None and abs(found - float(chance)) < 0.5
                    else "its chances differ from the casts'")
    bounds = {float(one.get("most", one.get("least", -1))) for one in row.get("bounds", [])}
    for one in CAP.findall(said):
        if bounds and any(float(x) in bounds for x in one if x):
            return "it states a bound the data holds"
    if LOG10.search(said) and (row.get("screenTotal") or {}).get("scale") == "log10":
        return "it states the log10 scaling the data holds"
    return None


def tome_flags(value: dict[str, Any], names: dict[str, str]) -> str | None:
    """Why a TomeNote display repeats or rewords the Tome line's name, or None."""
    if value["field"] != "display" or MARKUP.search(value["value"]):
        return None
    game = next((name for key, name in names.items() if key.startswith(value["row"].split("|")[0][:40])), None)
    if game is None:
        return None
    ratio = difflib.SequenceMatcher(None, _plain(value["value"]).lower(), game.lower()).ratio()
    return "it rewords the Tome line's name with nothing of the wiki's" if ratio >= 0.6 else None


def cargo_flags(wiki: Wiki, values: list[dict[str, Any]], data: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Every Cargo note value flagged against its data page. ``data`` stands in for the live pages."""
    def page(title: str) -> Any:
        if data is not None and title in data:
            return data[title]
        return json.loads(wiki.read(title) or "{}")

    talents: dict[str, dict[str, Any]] = {}
    for row in page("Module:Talent/data.json")["_tables"]["talents"]["rows"]:
        talents.setdefault(row["name"], row)
    tome = {row["nameKey"]: row["name"] for row in page("Module:Tome/data.json")["_tables"]["lines"]["rows"]}
    flagged: list[dict[str, Any]] = []
    for one in values:
        why = None
        if one["template"] == "TalentNote":
            why = talent_flags(one, talents.get(one["row"].split("|")[0]))
        elif one["template"] == "TomeNote":
            why = tome_flags(one, tome)
        if why:
            flagged.append(one | {"test": "cargo", "why": why})
    return flagged
