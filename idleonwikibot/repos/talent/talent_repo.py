"""Talents, in the order the game numbers them."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talent.talent import Talent
from idleonwikibot.repos.base import Repository


class TalentRepo(Repository[Talent]):
    """Every talent, indexed by id.

    ``TalentIconNames`` is the English name list -- despite the name, it is what
    the game shows, and it is the list the icon numbering follows. Descriptions
    come from ``TalentDescriptions``, whose entries are four parallel lists; only
    the description and the bonus line are of use here.
    """

    sections = ("TalentIconNames", "TalentDescriptions")
    category = "Talents"

    def build(self) -> None:
        names = self.section()
        details = self.section("TalentDescriptions")
        if len(details) != len(names):
            self.version.problem(
                f"TalentDescriptions has {len(details)} entries but TalentIconNames "
                f"has {len(names)}; descriptions may be misaligned."
            )
        for index, name in enumerate(names):
            detail = details[index] if index < len(details) else []
            self.add(
                str(index),
                Talent(
                    id=index,
                    name=str(name),
                    description=_line(detail, 0),
                    bonus=_line(detail, 2),
                ),
            )


def _line(detail: Any, at: int) -> str:
    """One of a talent's parallel single-item lists, or blank."""
    if not isinstance(detail, list) or at >= len(detail):
        return ""
    part = detail[at]
    if isinstance(part, list):
        return str(part[0]) if part else ""
    return str(part)
