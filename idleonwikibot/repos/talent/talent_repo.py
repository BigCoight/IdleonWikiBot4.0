"""Talents, in the order the game numbers them, with what the other tables add."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.talent.talent import Talent
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.talent.active_talent_repo import ActiveTalentRepo, move_key
from idleonwikibot.repos.talent.talent_enhancement_repo import TalentEnhancementRepo


class TalentRepo(Repository[Talent]):
    """Every talent, indexed by id, with the attack move and the enhancement.

    ``TalentIconNames`` is the English name list -- despite the name, it is what
    the game shows, and it is the list the icon numbering follows. Descriptions
    come from ``TalentDescriptions``, whose entries are four parallel lists; only
    the description and the bonus line are of use here.

    **Three tables, three different keys, one subject.** The attack moves are
    keyed by the move's name and the enhancements by the talent's id, so neither
    shares a key with this repository and neither could be found by comparing
    keys. Joined here, a talent is one row.

    **The name join is exact and is checked rather than assumed.** All 92 moves
    that match a talent match exactly one; the 93rd, ``FROM_DOWNTOWN``, matches
    no talent at all and is reported. That is why `ActiveTalentRepo` is still
    written out: it holds a row this repository cannot, and a merge that loses a
    row is not a merge. `TalentEnhancementRepo` is not written out, because all
    eleven of its rows land here.

    Two more talent tables are deliberately *not* joined. `TalentTreeRepo` is per
    class rather than per talent -- it names which talents a class gets, and
    lands 428 references here -- and `LegendTalentRepo` shares not one name with
    this table, so world 7's legend talents are a different subject wearing a
    similar word.
    """

    sections = ("TalentIconNames", "TalentDescriptions")
    category = "Talents"

    moves: ActiveTalentRepo
    enhancements: TalentEnhancementRepo

    def build(self) -> None:
        names = self.section()
        details = self.section("TalentDescriptions")
        if len(details) != len(names):
            self.version.problem(
                f"TalentDescriptions has {len(details)} entries but TalentIconNames "
                f"has {len(names)}; descriptions may be misaligned."
            )
        claimed: set[str] = set()
        for index, name in enumerate(names):
            detail = details[index] if index < len(details) else []
            key = move_key(name)
            move = self.moves.get(key)
            if move is not None:
                claimed.add(key)
            enhancement = self.enhancements.get(str(index))
            self.add(
                str(index),
                Talent(
                    id=index,
                    name=str(name),
                    description=_line(detail, 0),
                    bonus=_line(detail, 2),
                    active=move,
                    enhancement="" if enhancement is None else enhancement.description,
                ),
            )
        self._report_unclaimed(claimed)

    def _report_unclaimed(self, claimed: set[str]) -> None:
        """Attack moves no talent is named after.

        One on 1.20d, and it is the reason `ActiveTalentRepo` still writes a file
        of its own. Counting them silently would let a patch quietly detach a
        dozen moves from their talents and still look joined.
        """
        for key in self.moves.by_key:
            if key not in claimed:
                self.version.problem(
                    f"Attack move {key!r} matches no talent in TalentIconNames, so "
                    f"it appears only in ActiveTalentRepo"
                )


def _line(detail: Any, at: int) -> str:
    """One of a talent's parallel single-item lists, or blank."""
    if not isinstance(detail, list) or at >= len(detail):
        return ""
    part = detail[at]
    if isinstance(part, list):
        return str(part[0]) if part else ""
    return str(part)
