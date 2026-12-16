"""SpelunkingRules: Spelunking's constants: character slots, run bonus texts and auto mode."""

from __future__ import annotations

from idleonwikibot.models._core.types import Count
from idleonwikibot.models.world_7.spelunking.auto_mode import SpelunkingAutoElixir
from idleonwikibot.models.world_7.spelunking.spelunking_rules import (
    SpelunkingRules as SpelunkingRulesModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.spelunking.spelunking_auto_mode_repo import (
    SpelunkingAutoModeRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_rules_repo import (
    SpelunkingRulesRepo,
)

#: The one row's key: the primary's.
KEY = "spelunking"


class SpelunkingRulesRow(SpelunkingRulesModel):
    """Spelunking's constants in one row: character slots, run bonus texts and auto mode."""

    shop_upgrade: str | None = None
    gem_purchase: str | None = None
    max_tier: Count | None = None
    tutorial_steps: Count | None = None
    full_clear_option: Count | None = None
    update_ms: Count | None = None
    step_base: Count | None = None
    extra_step_every: Count | None = None
    acts_below: Count | None = None
    after_elixir: Count | None = None
    after_hole: Count | None = None
    spot_tries: Count | None = None
    grid_cells: Count | None = None
    reach_list: Count | None = None
    cost_list: Count | None = None
    elixirs: list[SpelunkingAutoElixir] | None = None


class SpelunkingRules(Combined[SpelunkingRulesRow]):
    """Spelunking's constants: character slots, run bonus texts and auto mode. One row, under the primary's key."""

    primary = SpelunkingRulesRepo
    place = Place("Spelunking", plumbing=True)
    joins = (Join(SpelunkingAutoModeRepo, key=KEY),)
