"""An upgrade's hidden caps as a table publishes them: the caps (:mod:`views.upgrade_caps`) and the
note written under the upgrade.
"""

from __future__ import annotations

import math
from collections.abc import Iterable
from typing import TypedDict

from idleonwikibot.core.wiki.curves import curve, curve_text
from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.table import PageRow, RowSource
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.models._core.types import spaced, whole_or_float
from idleonwikibot.models.overrides.wiki.upgrade_cap_parts import (
    UpgradeCapPartsFile,
    UpgradeCapPartsPart,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.views.plumbing.bonus_index.capped_bonuses import CappedListing
from idleonwikibot.views.plumbing.bonus_index.hidden_caps import HiddenCap, HiddenCaps
from idleonwikibot.views.upgrade_cap_parts import Part
from idleonwikibot.views.upgrade_caps import Cap

#: The figures a solved cap keeps: past them the halving that found it is its own error.
FIGURES = bot_parameter(9, why="the figures a halved amount is exact to")


class PublishedCap(TypedDict, total=False):
    """One cap as the data page holds it."""

    cap: float
    doubledBy: str
    shared: list[str]
    others: int


class CapFields(TypedDict):
    """A row's caps, their note, and the lines of its capped places; each None where it has none."""

    caps: list[PublishedCap] | None
    capNote: str | None
    capLines: list[str] | None


def _published(one: Cap) -> PublishedCap:
    held: PublishedCap = {"cap": whole_or_float(figure(one.cap, FIGURES))}
    if one.doubled_by:
        held["doubledBy"] = one.doubled_by
    if one.shared:
        held["shared"] = list(one.shared)
    if one.others:
        held["others"] = one.others
    return held


def _said(one: Cap) -> str:
    """The cap in plain words: ``Stops at {{Numdisplay|50}}, which it reaches only with Organic Labels.``"""
    cap = "{{Numdisplay|" + figure(one.cap, FIGURES) + "}}"
    more = [str(one.others) + (" other bonuses" if one.others > 1 else " other bonus")] if one.others else []
    if one.shared or more:
        return "Shares a limit of " + cap + " with " + listed([*map(shown_name, one.shared), *more]) + "."
    if one.doubled_by:
        return "Stops at " + cap + ", which it reaches only with " + one.doubled_by + "."
    if one.spends:
        return "Stops at " + cap + ", so " + one.spends + " add nothing to it."
    return "Stops at " + cap + "."



#: The most bonuses a note names; more are counted.
NAMED = bot_parameter(5, why="a longer list of names hides the limit it is about")


def _hidden(one: HiddenCap) -> str:
    limit = "{{Numdisplay|" + figure(one.limit, FIGURES) + "}}" + one.unit
    others = listed(map(shown_name, one.shared)) if len(one.shared) <= NAMED else f"{len(one.shared)} other bonuses"
    said = f"{one.about or 'It'} stops at {limit}"
    if one.shared:
        said = f"{said}, counting {others}" if one.about else f"Shares a limit of {limit} with {others}"
    elif not one.about:
        said = f"Stops at {limit}"
    if one.level is not None:
        said += f", at level {one.level}"
    if one.doubled_by:
        said += f", which it reaches only as a {one.doubled_by}"
    if one.raised_to is not None:
        said += f". {listed(map(shown_name, one.raised_by))} raise the limit, to {figure(one.raised_to)}{one.unit} at most"
    return said + "."


def hidden_cap_note(caps: Iterable[HiddenCap]) -> str | None:
    """The note under a bonus the game stops short of what it shows (``Stops at {{Numdisplay|35}}%.``); None for no cap."""
    return " ".join(map(_hidden, caps)) or None



def row_note(source: Source, repository: type[RowSource[PageRow]], key: object) -> str | None:
    """The note on the hidden caps of the row of ``repository`` with this key, or this name; None where a page notes none."""
    return hidden_cap_note(source.repo(HiddenCaps).of_row(repository.__name__, key))


def cap_column(source: Source, repository: type[RowSource[PageRow]], key: object) -> dict[str, str]:
    """``capNote`` for the row of ``repository`` with this key, or this name; no column where a page notes no hidden cap of it."""
    note = row_note(source, repository, key)
    return {} if note is None else {"capNote": note}


def cap_fields(caps: tuple[Cap, ...], lines: list[str] | None = None) -> CapFields:
    """A row's caps and what a table writes under it: one line per capped place where ``lines``
    names them (:func:`cap_lines`), else a note (``Stops at {{Numdisplay|50}}, which it reaches
    only with Organic Labels.``); none where it has none."""
    if not caps and not lines:
        return {"caps": None, "capNote": None, "capLines": None}
    return {"caps": [_published(one) for one in caps] or None,
            "capNote": None if lines else " ".join(map(_said, caps)), "capLines": lines or None}


#: The digits a level is rounded to before it is rounded up: past them is the halving's own error.
LEVEL_DIGITS = bot_parameter(6, why="the halving that finds a cap's amount is exact far past this")
#: A capped place's value as a percentage: the code holds a chance as a share.
PERCENT = bot_parameter(100, why="a share written as a percentage")


def _words(upgrade: str) -> list[UpgradeCapPartsPart]:
    return [one for one in override_file(UpgradeCapPartsFile).part if one.upgrade == upgrade]


def _fill(part: Part, scale: float, per_level: float) -> str:
    """The place's value as a per-level fill: ``{0.5 per level}``, ``{50 × level ÷ (150 + level)}``."""
    if part.per is not None:
        return curve_text(curve("add", per=part.per * per_level * scale, base=part.base * scale))
    if part.most is None or part.half is None or part.base:
        raise ValueError(f"a capped place of no shape a table writes: {part}")
    return curve_text(curve("decay", x1=part.most * scale, x2=part.half / per_level))


def _line(part: Part, entry: UpgradeCapPartsPart, per_level: float) -> str:
    scale, unit = (PERCENT, "%") if entry.percent else (1, "")
    lead = "+" if not part.base else ""
    cap = "{{Numdisplay|" + figure(part.cap * scale, FIGURES) + "}}" + unit
    if part.reached is None:
        return f"{entry.words}: {lead}{_fill(part, scale, per_level)}{unit}, never reaching its {cap} limit."
    level = math.ceil(float(figure(part.reached / per_level, LEVEL_DIGITS)))
    return f"{entry.words}: {lead}{_fill(part, scale, per_level)}{unit}, up to {lead}{cap} at level {level}."


def cap_lines(upgrade: str, parts: tuple[Part, ...] | None, per_level: float) -> list[str] | None:
    """One line per capped place ``upgrade``'s amount is read in, in the code's order, worded by
    ``overrides/wiki/upgrade_cap_parts.toml``; None for an upgrade it names no place of, and on a
    build that holds no caps (``parts`` None).

    Raises:
        ValueError: A place the file has no entry for, or an entry the build has no place for.
    """
    entries = _words(upgrade)
    if not entries or parts is None:
        return None
    lines: list[str] = []
    for part in parts:
        found = [one for one in entries if math.isclose(one.cap, part.cap)]
        if len(found) != 1:
            raise ValueError(f"{upgrade}: name its place capped at {part.cap} once in upgrade_cap_parts.toml")
        lines.append(_line(part, found[0], per_level))
    held = {part.cap for part in parts}
    stale = [one.cap for one in entries if not any(math.isclose(one.cap, cap) for cap in held)]
    if stale:
        raise ValueError(f"{upgrade}: the build caps no place at {stale}; drop it from upgrade_cap_parts.toml")
    return lines


def capped_note(one: CappedListing) -> str:
    """The note on a bonus's hidden caps, as its own page writes it, each capped place on a line of its own."""
    held = one.upgrade_caps or ()
    fields = cap_fields(held, cap_lines(spaced(one.key), one.cap_parts or (), one.per_level) if held else None)
    return "<br>".join(fields["capLines"] or filter(None, (hidden_cap_note(one.hidden_caps or []), fields["capNote"])))
