"""TournamentShopItem."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.plumbing.server.server_documents import TournamentReading
from idleonwikibot.models.plumbing.server.tournament_shop_item import TournamentShopItem
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos._core.version import Version

#: The section the server pass writes the tournament document as.
TOURNAMENT = "_server_tournament"

#: `CompanionDB`'s column holding the companion's id.
COMPANION_ID = section_column(0)


def companion_ids(version: Version) -> dict[int, str]:
    """Each ``CompanionDB`` row's companion id, by the row's position."""
    return {index: row.values[COMPANION_ID] for index, row in rows_of(version, Texts, "CompanionDB").items()}


def zipped(columns: tuple[list[int], list[int], list[int]]) -> list[list[int]] | None:
    """Three parallel columns of the tournament document as rows, as the game zips them.

    None where the three are not the same length, which the game answers with
    no rows at all. **The level-ups are zipped only when the shop's own three
    columns agree** -- ``firebase.js`` builds them inside the shop's length
    check -- so a caller zipping level-ups asks about both.
    """
    if len({len(part) for part in columns}) != 1:
        return None
    return [list(row) for row in zip(*columns, strict=True)]


def shop_rows(reading: TournamentReading) -> list[list[int]] | None:
    """The shop's offers zipped from ``I``, ``B`` and ``A``."""
    fields = reading.fields
    return zipped((fields.companions, fields.base_prices, fields.prices))


class TournamentShopItemRepo(Repository[TournamentShopItem]):
    """The tournament shop on the day the server was last read for this build.

    Keyed by the shop's slot, which is the order the game draws them in.
    """

    sections = ("CompanionDB",)
    reading = Section(TournamentReading, TOURNAMENT, one=True)
    place = Place("Server")

    def build(self) -> None:
        rows = shop_rows(self.reading)
        if rows is None:
            self.version.problem(
                f"{TOURNAMENT}: I, B and A differ in length, so the game shows no shop"
            )
            return
        add_offers(self, rows, self.reading, TournamentShopItem)


def add_offers[M: Model](
    repo: Repository[M],
    rows: list[list[int]],
    reading: TournamentReading,
    model: type[M],
) -> None:
    """Add one model per zipped row, with its companion's id and the reading's moment."""
    companions = companion_ids(repo.version)
    for slot, row in enumerate(rows):
        index = row[0]
        companion_id = companions.get(index)
        if companion_id is None:
            repo.version.problem(
                f"{TOURNAMENT} slot {slot}: no CompanionDB row {index!r}"
            )
        try:
            offer = model.from_row(row, companion_id=companion_id, shop_day=reading.fields.shop_day, taken=reading.taken)
        except ValueError as error:
            repo.version.problem(f"{TOURNAMENT} slot {slot}: {error}")
            continue
        repo.add(f"Slot {slot}", offer)
