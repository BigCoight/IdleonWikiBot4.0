"""The forge's upgrades, as far as the game's tables hold them."""

from __future__ import annotations

from idleonwikibot.facts.world_1.forge.forge_upgrade_texts import FORGE_UPGRADE_TEXTS
from idleonwikibot.models._core.plain_values import whole_of
from idleonwikibot.models.world_1.forge.forge_upgrade import ForgeUpgrade
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding each upgrade's maximum level, by the name
#: `overrides/tables/randolist.toml` gives it and verifies on every load.
MAX_LEVELS = "max_lv_forge_upgrades"


class ForgeUpgradeRepo(Repository[ForgeUpgrade]):
    """`RANDOlist[42]`, keyed by the upgrade's position.

    No section of its own: the list is read through `RandoListRepo` by name, so
    a list the game inserts ahead of it is reported there rather than read here
    as maximum levels.
    """

    sections = ()
    place = Place("Forge")

    randolist: RandoListRepo

    def build(self) -> None:
        try:
            levels = self.randolist.elements(MAX_LEVELS)
        except KeyError:
            self.version.problem(
                f"RANDOlist has no entry named {MAX_LEVELS!r}, so no forge upgrade "
                f"can be read"
            )
            return
        texts = self.fact(FORGE_UPGRADE_TEXTS)
        words = texts.upgrades if texts is not None else []
        if texts is not None and len(words) != len(levels):
            self.version.problem(
                f"the forge screen pushes {len(words)} upgrade texts for {len(levels)} max levels"
            )
        for index, value in enumerate(levels):
            try:
                upgrade = ForgeUpgrade(
                    index=index,
                    max_level=whole_of(value),
                    name=words[index].name if index < len(words) else "",
                    description=words[index].description if index < len(words) else "",
                )
            except ValueError as error:
                self.version.problem(f"RANDOlist {MAX_LEVELS} {index}: {error}")
                continue
            self.add(str(index), upgrade)
