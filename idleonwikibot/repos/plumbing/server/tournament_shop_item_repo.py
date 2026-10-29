"""TournamentShopItem."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.plumbing.server.tournament_shop_item import TournamentShopItem
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The section the server pass writes the tournament document as.
TOURNAMENT = "_server_tournament"

#: `CompanionDB`'s column holding the companion's id.
COMPANION_ID = section_column(0)


def zipped(
    fields: dict[str, Any], columns: tuple[str, str, str]
) -> list[list[Any]] | None:
    """Three parallel columns of the tournament document as rows, as the game zips them.

    None where the three are not the same length, which the game answers with
    no rows at all. **The level-ups are zipped only when the shop's own three
    columns agree** -- ``firebase.js`` builds them inside the shop's length
    check -- so a caller zipping level-ups asks about both.
    """
    parts = [fields.get(name) or [] for name in columns]
    if len({len(part) for part in parts}) != 1:
        return None
    return [list(row) for row in zip(*parts, strict=True)]


class TournamentShopItemRepo(Repository[TournamentShopItem]):
    """The tournament shop on the day the server was last read for this build.

    Keyed by the shop's slot, which is the order the game draws them in.
    """

    sections = (TOURNAMENT, "CompanionDB")
    place = Place("Server")

    def build(self) -> None:
        payload = self.section(TOURNAMENT)
        fields = payload["fields"]
        rows = zipped(fields, ("I", "B", "A"))
        if rows is None:
            self.version.problem(
                f"{TOURNAMENT}: I, B and A differ in length, so the game shows no shop"
            )
            return
        add_offers(self, rows, fields, payload, TournamentShopItem)


def add_offers[M: Model](
    repo: Repository[M],
    rows: list[list[Any]],
    fields: dict[str, Any],
    payload: dict[str, Any],
    model: type[M],
) -> None:
    """Add one model per zipped row, with its companion's id and the reading's moment."""
    companions = repo.section("CompanionDB")
    for slot, row in enumerate(rows):
        index = row[0]
        known = isinstance(index, int) and 0 <= index < len(companions)
        if not known:
            repo.version.problem(
                f"{TOURNAMENT} slot {slot}: no CompanionDB row {index!r}"
            )
        try:
            offer = model.from_row(
                row,
                companion_id=str(companions[index][COMPANION_ID]) if known else None,
                shop_day=fields.get("S"),
                taken=payload["taken"],
            )
        except ValueError as error:
            repo.version.problem(f"{TOURNAMENT} slot {slot}: {error}")
            continue
        repo.add(f"Slot {slot}", offer)
