"""Companion."""

from __future__ import annotations

from idleonwikibot.models.misc.companion import Companion
from idleonwikibot.models.misc.companion_pool import CompanionPool
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.companion_bundle_repo import CompanionBundleRepo
from idleonwikibot.repos.misc.companion_odds_repo import CompanionOddsRepo
from idleonwikibot.repos.misc.companion_pool_repo import CompanionPoolRepo
from idleonwikibot.repos.names import NameSource


class CompanionRepo(Repository[Companion]):
    """`CompanionDB`, joined to how each companion is come by.

    The row says what a companion does and what recycling it returns. It does
    not say how a player gets one, and that is in two other sections: the pools
    and lists of `CompanionSetsInfo`, and the Gem Shop bundles of
    `PetIDtoBundle`. Both are joined here **by the row's position**, because
    that is the only key either of them uses -- neither names a companion.

    A companion in no pool and no bundle keeps both empty. That is not a fault:
    the game defines 175 rows and gives a way to come by fewer.

    **The key is the internal name and one name is used twice.** `slimeB` is
    row 96, whose bonus reads *"Not officially in the game and may never be"*,
    and row 160, which is the real Glunko The Massive. The later row wins, which
    is the right one -- and the collision is reported rather than swallowed,
    because the two rows join to different pools and only one of them can.
    """

    sections = ("CompanionDB",)
    category = "Misc"
    names_from = NameSource.MONSTER

    pools: CompanionPoolRepo
    bundles: CompanionBundleRepo
    odds: CompanionOddsRepo

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = Companion.from_row(raw)
            except ValueError as error:
                self.version.problem(f"CompanionDB row {index}: {error}")
                continue
            if self.contains(str(row.id)):
                self.version.problem(
                    f"CompanionDB row {index} repeats the name {row.id!r}; the "
                    f"later row wins and the earlier one's pool is not kept"
                )
            pool = self.pools.of(index)
            sold = self.bundles.get(str(index))
            self.add(
                str(row.id),
                row.model_copy(
                    update={
                        "order": index,
                        "chances": self._chances(pool, index),
                        "pool": pool.order if pool else None,
                        "band": pool.band_of(index) if pool else None,
                        "bundle": sold.bundle if sold else "",
                    }
                ),
            )

    def _chances(self, pool: CompanionPool | None, member: int) -> list[float]:
        """This companion's pull chance per food tier, as a percentage.

        A band's share is split evenly between the companions in it, so the
        answer needs the band and how many share it.

        Returns:
            Empty where the game says nothing -- a companion outside a pulled
            pool, a pool with no odds extracted, or **a pool the extracted odds
            do not describe**, which is Legacy. **Not a zero**: nought is a
            companion that cannot be pulled, and this is one nobody has asked
            about.
        """
        if pool is None or not pool.is_pulled or not pool.current_odds:
            return []
        band = pool.band_of(member)
        size = pool.band_size(band) if band is not None else 0
        if band is None or size <= 0:
            return []
        tiers = sorted(self.odds.items(), key=lambda pair: int(pair[0]))
        return [round(one.share(band) / size * 100, 2) for _key, one in tiers]
