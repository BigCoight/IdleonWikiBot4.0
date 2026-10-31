"""Every talent book the game hands out, gathered by the talent it is for.

**A talent has no maximum level of its own.** The game keeps a maximum per
character and raises it when a book is used: ``TalentBook1`` is one item, and
the quantity argument of whatever hands it over is a packed code -- a digit
for the width of a slot's number, the number, the level -- and the game reads
the talent as ``TalentOrder[slot]``. ``3615100`` is slot 615, Cash Money, to
level 100. What a talent's maximum can reach is therefore
the highest level any of its books gives, and this repository is where that is
read: every route the game hands a book out by, each turned into a
`TalentBook` on the talent it names.

Six routes run, over repositories already built: a monster's own drops, the
shared drop tables monsters roll onto, quest rewards, the Flurbo Shop's book
rows, and what the game's own code hands over (the ``_grants`` section, whose
packed codes `core.extract.packed_codes` reads). The weekly boss's shop and the
Liquid Shop give their books in code, so they arrive as code grants.

**A code that names no talent is reported, never guessed at.** A code whose
talent is chosen when the game runs is resolved only where the list it is
chosen from belongs to a route that names its rows -- the Flurbo Shop reads
``RANDOlist[44]`` by the row bought, and its rows say which talent each is --
and the row's own name must agree with the list, or nothing is recorded.

**Three routes set a talent's most levels without a book** (the
``talent_max_routes`` fact), and are read here beside the books, each as the
level it gives: a merit shop row (each purchase raises the talent by its
amount, so its most is the amount times the row's most purchases), a dream
cloud, and an Upgrade Vault upgrade whose bonus is the level (its most: the
upgrade's amount per level times its most levels).

**The Talent Book Library's VIP shelf** lends each of its talents' books
once the player's VIP membership reaches the shelf's threshold for it
(`TalentLibraryVipRepo`), at the Library's highest book level: the
``library_book_max`` fact's base and terms, each at its own highest (an
artifact at its best form, a Salt Lick upgrade and a merit at their most
levels), with the summoning win bonus, which grows with wins, as ``more``.

**What is deliberately not here.** A merit shop row that raises a miniboss's chance to drop star
talents is a bonus to a drop, not a source of one -- the drops themselves are
code grants on the kill handler.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.models._core.plain_values import Figures
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    TalentBooks,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.drop_tables import DropTableReads
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.account.upgrade_vault.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.general.maps.map_repo import MapRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
from idleonwikibot.repos.talents.talent_book_library.talent_book_code import (
    TalentBookCodeBooks,
)
from idleonwikibot.repos.talents.talent_book_library.talent_book_levels import (
    TalentBookLevels,
)
from idleonwikibot.repos.talents.talent_book_library.talent_book_sources import (
    TalentBookSources,
)
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
    DungeonFlurboShopRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import AlchemyShopRewardFacts
from idleonwikibot.repos.world_2.island_expeditions.island_expedition_facts import (
    IslandExpeditionFacts,
)
from idleonwikibot.repos.world_3.construction.salt_lick.salt_lick_repo import SaltLickRepo
from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
    SailingArtifactRepo,
)
from idleonwikibot.repos.world_6.summoning.summoning_win_bonus_repo import (
    SummoningWinBonusRepo,
)


class TalentBookRepo(TalentBookSources, TalentBookCodeBooks, TalentBookLevels, DropTableReads, Repository[TalentBooks]):
    """Every talent the game hands a book out for, with each book, keyed by talent id."""

    talent_order = Section(Figures, "TalentOrder", one=True)
    place = Place("Talent Book Library")
    facts_optional = True

    talents: TalentRepo
    enemies: MonsterDropRepo
    monsters: MonsterRepo
    tables: DropTableRepo
    sub_tables: DropTableSourceRepo
    lists: RandoListRepo
    maps: MapRepo
    #: None for a build older than these tables; see `Repository.optional_dependencies`.
    quests: NpcRepo | None
    flurbo: DungeonFlurboShopRepo | None
    merits: TaskShopUpgradeRepo | None
    vault: VaultUpgradeRepo | None
    artifacts: SailingArtifactRepo | None
    salts: SaltLickRepo | None
    wins: SummoningWinBonusRepo | None
    islands: IslandExpeditionFacts | None
    liquid_rewards: AlchemyShopRewardFacts | None
    liquid_costs: AlchemyLiquidShopCostRepo | None

    def build(self) -> None:
        names = {int(one.id): str(one.name) for one in self.talents.as_list}
        self._order = [int(one) for one in self.talent_order.values]
        found: dict[int, list[TalentBook]] = defaultdict(list)
        self._drops(found)
        self._drop_tables(found)
        self._quests(found)
        self._flurbo(found, names)
        self._code(found)
        self._raised(found)
        self._library(found)
        unknown = sorted(talent for talent in found if talent not in names)
        if unknown:
            self.version.problem(
                f"TalentBookRepo: books name talents the talent table does not hold: {unknown}"
            )
        for talent in sorted(found):
            if talent in names:
                self.add(
                    str(talent),
                    TalentBooks(
                        talent=talent, name=names[talent], books=_unique(found[talent])
                    ),
                )

    # ------------------------------------------------------------------
    # Routes
    # ------------------------------------------------------------------


def _unique(books: list[TalentBook]) -> list[TalentBook]:
    """One talent's books with the identical repeats dropped, order kept.

    The game's code grants one book at several points of one handler, and a
    shared table lists one monster twice; an identical book says nothing new.
    """
    seen: set[str] = set()
    kept: list[TalentBook] = []
    for one in books:
        signature = one.model_dump_json()
        if signature not in seen:
            seen.add(signature)
            kept.append(one)
    return kept
