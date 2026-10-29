"""Every talent, joined from the three tables that describe one."""

from __future__ import annotations

from idleonwikibot.models.talents.talent import Talent
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.membership import Membership
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import rando_list_numbers
from idleonwikibot.repos.talents.active_talent_repo import ActiveTalentRepo, move_key
from idleonwikibot.repos.talents.talent_detail_repo import TalentDetailRepo
from idleonwikibot.repos.talents.talent_enhancement_repo import TalentEnhancementRepo

#: The `RANDOlist` entries listing talents without a library book, and attacks
#: usable in a dungeon, by their names in `overrides/tables/randolist.toml`.
NO_BOOK, DUNGEON_ATTACKS = "talent_ids_not_in_lib", "id_attacks_party_dungeons"


class TalentRepo(Repository[Talent]):
    """Every talent with its attack move and its enhancement, indexed by id.

    Three tables describe a talent and **each keys it differently** -- the
    talent table by position, the attack moves by the move's name, the
    enhancements by the talent's id -- so no two of them share a key and no
    comparison of keys can tell they are about one subject. They are joined
    here, and all three are still published on their own.

    **The name join is exact and is checked rather than assumed.** All 92 moves
    that match a talent match exactly one; the 93rd, ``FROM_DOWNTOWN``, matches
    no talent at all and is reported every run. Counting the unmatched instead
    of naming them would let a patch quietly detach a dozen moves and leave this
    still looking joined.

    Two more talent tables are deliberately *not* joined. `TalentTreeRepo` is per
    class rather than per talent -- it names which talents a class gets, and
    lands 428 references here -- and `LegendTalentRepo` shares not one name with
    the talent table, so world 7's legend talents are a different subject wearing
    a similar word.
    """

    place = Place("Talents")

    details: TalentDetailRepo
    moves: ActiveTalentRepo
    enhancements: TalentEnhancementRepo

    def build(self) -> None:
        # Two flags no talent table holds: the game lists the talent ids in `RANDOlist` entries instead. Each
        # list answers per id (`Membership`): yes, no, or unknown on a build without the list.
        no_book = self._ids(NO_BOOK)
        in_dungeons = self._ids(DUNGEON_ATTACKS)
        claimed: set[str] = set()
        for key, detail in self.details.items():
            key_for_move = move_key(detail.name)
            move = self.moves.get(key_for_move)
            if move is not None:
                claimed.add(key_for_move)
            enhancement = self.enhancements.get(key)
            self.add(
                key,
                Talent(
                    id=detail.id,
                    name=detail.name,
                    detail=detail,
                    active=move,
                    enhancement="" if enhancement is None else enhancement.description,
                    library_book=no_book.lacks(detail.id),
                    # Only an attack can be used in a dungeon or not.
                    usable_in_dungeons=None if move is None else in_dungeons.holds(detail.id),
                ),
            )
        self._report_unclaimed(claimed)

    def _ids(self, listing: str) -> Membership[int]:
        """The talent ids a `RANDOlist` entry lists; unknown without it."""
        return rando_list_numbers(self, listing)

    def _report_unclaimed(self, claimed: set[str]) -> None:
        """Attack moves no talent is named after.

        One on 1.20d. `ActiveTalentRepo` publishes it and this repository cannot,
        which is a real gap rather than a rounding error: a move with no talent
        is reachable only from that table.
        """
        for key in self.moves.by_key:
            if key not in claimed:
                self.version.problem(
                    f"Attack move {key!r} matches no talent in TalentIconNames, so "
                    f"it appears only in ActiveTalentRepo"
                )
