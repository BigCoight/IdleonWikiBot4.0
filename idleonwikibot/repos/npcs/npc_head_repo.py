"""What is known about each NPC besides its dialogue."""

from __future__ import annotations

import random
from typing import Any

from idleonwikibot.models.npcs.npc_head import NpcHead
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load, worlds
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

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
    place = Place("NPCs")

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

    def for_npc(self, name: str) -> NpcHead:
        """The head for an NPC: the one recorded, or only its rolled joke fields.

        An NPC with no world and nothing recorded still has the running joke.
        """
        found = self.get(name)
        if found is not None:
            return found
        return NpcHead(**self._joke(name, {}))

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

    def _joke(self, name: str, entry: dict[str, Any]) -> dict[str, Any]:
        """The three joke fields: the wiki's recorded values, rolled where missing.

        **Nothing in the game says any of this.** There is no star sign, no
        maiden name and no birth weight in the bundle. The values are the
        wiki's running joke, and `overrides/tables/npc_heads.toml` records the
        ones its pages carry.

        An NPC the table has no value for gets one rolled from its own name.
        `random.Random` hashes a string seed with SHA-512 rather than `hash()`,
        so the same NPC gets the same answer on every run, every machine and
        every Python. Each field is rolled only where it is missing, and the
        rolls are drawn in the same order whatever is recorded, so recording
        one value never changes another.
        """
        table = load("npc_heads")
        roll = random.Random(name)
        low, high = int(table["birth_weight_min"]), int(table["birth_weight_max"])
        rolled = {
            "birth_weight": roll.randint(low, high) / 100,
            "star_sign": roll.choice(table["star_signs"]),
            "mothers_maiden_name": roll.choice(table["maiden_names"]),
        }
        return {
            field: entry[field] if entry.get(field) not in (None, "") else value
            for field, value in rolled.items()
        }
