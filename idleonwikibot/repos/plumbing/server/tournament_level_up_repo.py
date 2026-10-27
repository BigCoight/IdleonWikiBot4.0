"""TournamentLevelUp."""

from __future__ import annotations

from idleonwikibot.models.plumbing.server.tournament_level_up import TournamentLevelUp
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.server.tournament_shop_item_repo import (
    TOURNAMENT,
    add_offers,
    zipped,
)


class TournamentLevelUpRepo(Repository[TournamentLevelUp]):
    """The tournament shop's companion level-ups on the day the server was last read.

    Keyed by the shop's slot. Empty when the shop's own columns disagree in
    length, because the game builds the level-ups only after that check passes.
    """

    sections = (TOURNAMENT, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        payload = self.section(TOURNAMENT)
        fields = payload["fields"]
        rows = zipped(fields, ("LI", "LB", "LA"))
        if zipped(fields, ("I", "B", "A")) is None or rows is None:
            self.version.problem(
                f"{TOURNAMENT}: the shop's or the level-ups' columns differ in "
                f"length, so the game shows no level-ups"
            )
            return
        add_offers(self, rows, fields, payload, TournamentLevelUp)
