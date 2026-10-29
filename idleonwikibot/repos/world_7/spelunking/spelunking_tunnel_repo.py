"""The spelunking tunnels."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.spelunking.tunnel import SpelunkingTunnel
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.spelunking.spelunking_discovery_repo import (
    SpelunkingDiscoveryRepo,
)

#: The three entries of `Spelunky` describing the tunnels. Named in
#: `overrides/names/section_indexes/` on content evidence -- no logic rule reads
#: any of them.
NAMES, BOSS_DEPTHS, LORE = section_indexes(
    "Spelunky", "TunnelNames", "TunnelBossDepth", "TunnelLoreBonus"
)


class SpelunkingTunnelRepo(Repository[SpelunkingTunnel]):
    """`Spelunky` at three entries, keyed by the tunnel's name.

    A tunnel's rocks come from `SpelunkingDiscoveryRepo`, which already carries the tunnel
    each rock belongs to; they are listed here by name rather than embedded, so
    a rock is described in one place.

    The section names 15 tunnels where `SpelunkRocks` groups rocks into 10, so
    five tunnels have no rocks yet. That is the game being ahead of itself, not
    a fault, and it is reported once rather than per tunnel.
    """

    sections = ("Spelunky",)
    spelunky_lists = Section(Texts, "Spelunky")
    place = Place("Spelunking")

    discoveries: SpelunkingDiscoveryRepo

    def build(self) -> None:
        rows = values_by_position(self.spelunky_lists)
        if len(rows) <= LORE:
            self.version.problem(
                f"Spelunky holds {len(rows)} entries; the tunnel rows go up to {LORE}"
            )
            return

        names, depths, lore = rows[NAMES], rows[BOSS_DEPTHS], rows[LORE]
        if not len(names) == len(depths) == len(lore):
            self.version.problem(
                f"The tunnel entries of Spelunky are not in step: "
                f"[{NAMES}] has {len(names)}, [{BOSS_DEPTHS}] {len(depths)} and "
                f"[{LORE}] {len(lore)}"
            )

        by_tunnel: dict[int, list[str]] = {}
        for rock in self.discoveries.as_list:
            by_tunnel.setdefault(int(rock.tunnel), []).append(str(rock.name))

        empty = 0
        for index, name in enumerate(names):
            found = by_tunnel.get(index, [])
            empty += not found
            tunnel = SpelunkingTunnel(
                index=index,
                name=name,
                boss_depth=(int(depths[index]) + 1 if index < len(depths) else 0),
                lore_bonus=lore[index] if index < len(lore) else "",
                discoveries=found,
            )
            self.add(str(tunnel.name), tunnel)
        if empty:
            self.version.problem(
                f"{empty} of the {len(names)} tunnels have no rocks in "
                f"SpelunkRocks, which groups them into "
                f"{len(by_tunnel)}"
            )
