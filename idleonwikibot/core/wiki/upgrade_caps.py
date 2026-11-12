"""An upgrade's hidden caps as a table publishes them: the caps (:mod:`views.upgrade_caps`) and the
note written under the upgrade.
"""

from __future__ import annotations

from typing import TypedDict

from idleonwikibot.core.wiki.numbers import figure, whole_or_float
from idleonwikibot.core.wiki.part import shown_name
from idleonwikibot.core.wiki.words import listed
from idleonwikibot.overrides.constants import bot_parameter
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
    """A row's caps and their note; both None where it has none."""

    caps: list[PublishedCap] | None
    capNote: str | None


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
    """``{{Numdisplay|50}}, reached only with Organic Labels``."""
    part = "{{Numdisplay|" + figure(one.cap, FIGURES) + "}}"
    if one.doubled_by:
        part += ", reached only with " + one.doubled_by
    more = [str(one.others) + (" other bonuses" if one.others > 1 else " other bonus")] if one.others else []
    if one.shared or more:
        part += ", counted together with " + listed([*map(shown_name, one.shared), *more])
    return part


def cap_fields(caps: tuple[Cap, ...]) -> CapFields:
    """A row's caps and the note a table writes under it:
    ``Capped at {{Numdisplay|50}}, reached only with Organic Labels.``; none where it has none."""
    if not caps:
        return {"caps": None, "capNote": None}
    return {"caps": [_published(one) for one in caps], "capNote": "Capped at " + "; at ".join(map(_said, caps)) + "."}
