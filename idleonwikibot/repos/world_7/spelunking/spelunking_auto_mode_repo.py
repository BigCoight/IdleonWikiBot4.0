"""How Spelunking's Auto button plays a delve, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_7.spelunking.spelunking_auto_mode import (
    SPELUNKING_AUTO_MODE,
    Elixir,
)
from idleonwikibot.models.world_7.spelunking.auto_mode import (
    SpelunkingAutoElixir,
    SpelunkingAutoMode,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.world_7.spelunking.elixirs.spelunking_elixir_repo import (
    SpelunkingElixirRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_shop.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)

#: The one row.
ONLY = "auto"


class SpelunkingAutoModeRepo(Repository[SpelunkingAutoMode]):
    """One row, ``auto``, from the ``spelunking_auto_mode`` code fact.

    The fact names the shop upgrade and the gem purchase by the positions the
    game reads them at; this resolves both to the rows there, and the gem
    purchase's highest count is the highest tier. **The fact numbers elixirs
    from 0, as the game's equipped-elixir list does; the rows number them
    from 1**, as :class:`SpelunkingElixirRepo` and the wiki's pictures do. A
    decaying effect's loss a depth is the decaying elixir's own quantity.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Spelunking")

    upgrades: SpelunkingUpgradeRepo
    gems: GemShopItemRepo
    potions: SpelunkingElixirRepo

    def build(self) -> None:
        found = self.fact(SPELUNKING_AUTO_MODE)
        if found is None:
            return
        upgrades = self.upgrades.as_list
        if found.shop_upgrade >= len(upgrades):
            self.version.problem(f"{SPELUNKING_AUTO_MODE.name}: the shop has no upgrade {found.shop_upgrade}")
            return
        gems = [one for one in self.gems.as_list if one.purchase_index == found.gem_item]
        if len(gems) != 1:
            self.version.problem(f"{SPELUNKING_AUTO_MODE.name}: {len(gems)} gem purchases count at {found.gem_item}, not one")
            return
        held = found.model_dump(exclude_unset=True)
        fields = {
            name: held[name]
            for name in SpelunkingAutoMode.model_fields
            if name not in ("shop_upgrade", "gem_purchase", "max_tier", "elixirs") and name in held
        }
        try:
            row = SpelunkingAutoMode(
                shop_upgrade=str(upgrades[found.shop_upgrade].name),
                gem_purchase=str(gems[0].shop_name),
                max_tier=gems[0].max_purchases,
                elixirs=[self._elixir(rule) for rule in found.elixirs],
                **fields,
            )
        except (ValueError, KeyError) as error:
            self.version.problem(f"{SPELUNKING_AUTO_MODE.name}: {error}")
            return
        self.add(ONLY, row)

    def _elixir(self, rule: Elixir) -> SpelunkingAutoElixir:
        """One rule, its elixirs numbered from 1 and its decay resolved.

        Raises:
            KeyError: If the rule names an elixir the elixir list does not hold.
        """
        position = rule.elixir + 1
        if rule.effect is not None and rule.effect != rule.elixir:
            raise KeyError(f"elixir {position} waits on elixir {rule.effect + 1}'s effect, not its own")
        decay = None
        if rule.decay_quantity is not None:
            decay = self.potions.require(str(rule.decay_quantity + 1)).quantity
        not_while = rule.not_while_effect
        return SpelunkingAutoElixir.model_validate({
            "elixir": self.potions.require(str(position)).position,
            "when": rule.when,
            "source": rule.source,
            "not_while": None if not_while is None else not_while + 1,
            "fraction": rule.fraction,
            "chance": rule.chance,
            "cells": rule.cells,
            "decay_base": rule.decay_base,
            "decay_percent": decay,
        })
