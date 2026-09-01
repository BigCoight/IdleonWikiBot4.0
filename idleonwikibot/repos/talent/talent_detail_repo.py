"""The talent table, in the order the game numbers them."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talent.talent_detail import TalentDetail
from idleonwikibot.repos.base import Repository


class TalentDetailRepo(Repository[TalentDetail]):
    """Every talent as the talent table has it, indexed by id.

    The attack moves and the enhancements are two other tables about the same
    talents, keyed by name and by id. `TalentRepo` joins all three; this is the
    one to read when the talent table alone is wanted.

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
                TalentDetail(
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
