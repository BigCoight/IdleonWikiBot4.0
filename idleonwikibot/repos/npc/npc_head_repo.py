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
    Everything else is `overrides/tables/npc_heads.toml`.

    The override is what makes this repository buildable at all: the rest of
    the answer is not in the bundle, and a scrape of the wiki is not something
    this can regenerate.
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
                    **self._joke(name),
                ),
            )

    def _worlds(self) -> dict[str, str]:
        """NPC name to world, from the seven lists the game groups them into."""
        names = worlds()
        found: dict[str, str] = {}
        for index, listing in enumerate(NPCS_BY_WORLD):
            if index >= len(names):
                self.version.problem(
                    f"overrides/tables/enemy_tables.toml names {len(names)} world(s) "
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

    def _joke(self, name: str) -> dict[str, Any]:
        """The three joke fields, rolled from the NPC's own name.

        **Nothing in the game says any of this.** There is no star sign, no
        maiden name and no birth weight in the bundle, and no code that makes
        one: it is the wiki's running joke, assigned at random. So there is
        nothing to be faithful to, and the only property worth having is that
        the answer never moves.

        Seeding on the name gives that. `random.Random` hashes a string seed
        with SHA-512 rather than `hash()`, so the same NPC gets the same answer
        on every run, every machine and every Python.

        **These were held in a table until they were rolled here**, lifted from
        3.0's published export because that export was the only record of an
        unseeded roll nobody could reproduce. Keeping them meant carrying that
        table's own damage -- 3.0 read the values through
        ``str.strip("$$NEWLINE$$")``, which strips a *set* of characters, so 41
        values beginning `$ N E W L I` had lost their first letter and had to be
        repaired by hand. Rolling every NPC ends both the table and the repairs.
        """
        table = load("npc_heads")
        roll = random.Random(name)
        low, high = int(table["birth_weight_min"]), int(table["birth_weight_max"])
        return {
            "birth_weight": roll.randint(low, high) / 100,
            "star_sign": roll.choice(table["star_signs"]),
            "mothers_maiden_name": roll.choice(table["maiden_names"]),
        }
