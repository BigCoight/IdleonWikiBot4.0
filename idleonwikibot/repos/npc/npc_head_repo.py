"""What is known about each NPC besides its dialogue."""

from __future__ import annotations

import random
from typing import Any

from idleonwikibot.models.npc.npc_head import NpcHead
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.overrides import load, worlds

#: The `RANDOlist` entries that group NPCs by world, in world order. Each is
#: verified against its recorded sample on every run by `RandoListRepo`, so a
#: list that moves is reported rather than silently renaming a world's NPCs.
NPCS_BY_WORLD = (
    "npcs_in_blunder",
    "npcs_in_yumyum",
    "npcs_in_frostbite",
    "npcs_in_nebulon",
    "npcs_in_smolderin",
    "npcs_in_spirited",
    "npcs_in_shimmerfin",
)


class NpcHeadRepo(Repository[NpcHead]):
    """An NPC's world, location and joke fields, keyed by its spaced name.

    The world is the game's: seven `RANDOlist` entries name which NPCs belong to
    which world, and 97 of the 122 NPCs with dialogue appear in one of them.
    Everything else is `overrides/npc_heads.toml`.

    3.0's version of this could not regenerate at all -- it was a `FileRepository`
    over a wiki scrape whose `generateRepo` raised -- so the override is what
    makes this repository buildable from the bundle plus a table anyone can edit.
    """

    sections = ("RANDOlist",)
    category = "Npc"

    rando: RandoListRepo

    def build(self) -> None:
        by_world = self._worlds()
        entries = {str(one["name"]): one for one in load("npc_heads").get("npc", [])}

        for name in sorted(set(by_world) | set(entries)):
            entry = entries.get(name, {})
            self.add(
                name,
                NpcHead(
                    world=by_world.get(name, ""),
                    location=str(entry.get("location", "")),
                    kind=str(entry.get("type", "")),
                    **self._joke(name, entry),
                ),
            )

    def _worlds(self) -> dict[str, str]:
        """NPC name to world, from the seven lists the game groups them into."""
        names = worlds()
        found: dict[str, str] = {}
        for index, listing in enumerate(NPCS_BY_WORLD):
            if index >= len(names):
                self.version.problem(
                    f"overrides/enemy_tables.toml names {len(names)} world(s) "
                    f"but {len(NPCS_BY_WORLD)} hold NPCs"
                )
                break
            try:
                members = self.rando.elements(listing)
            except KeyError:
                self.version.problem(
                    f"RANDOlist has no entry named {listing!r}, so the NPCs of "
                    f"{names[index]} have no world"
                )
                continue
            for member in members:
                found.setdefault(str(member).replace("_", " "), names[index])
        return found

    def _joke(self, name: str, entry: dict[str, Any]) -> dict[str, Any]:
        """The three joke fields, lifted where the table has them and rolled where not.

        Rolling is seeded on the NPC's own name, so the same NPC gets the same
        answer on every run and on every machine -- 3.0 used an unseeded global
        generator, which is why its values survive only in what it published.
        """
        if "star_sign" in entry and "mothers_maiden_name" in entry:
            return {
                "birth_weight": entry.get("birth_weight", 0),
                "star_sign": str(entry["star_sign"]),
                "mothers_maiden_name": str(entry["mothers_maiden_name"]),
                "rolled": False,
            }
        table = load("npc_heads")
        roll = random.Random(name)
        low, high = int(table["birth_weight_min"]), int(table["birth_weight_max"])
        return {
            "birth_weight": entry.get("birth_weight", roll.randint(low, high) / 100),
            "star_sign": entry.get("star_sign", roll.choice(table["star_signs"])),
            "mothers_maiden_name": roll.choice(table["maiden_names"]),
            "rolled": True,
        }
