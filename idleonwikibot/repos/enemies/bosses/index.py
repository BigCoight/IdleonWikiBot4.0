"""Every repository at Bosses and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.enemies.bosses.boss_details import BossDetails as BossDetails
from idleonwikibot.models.enemies.bosses.boss_entry import BossEntry as BossEntry
from idleonwikibot.models.enemies.bosses.boss_entry import Showdowns as Showdowns
from idleonwikibot.models.enemies.bosses.boss_entry import (
    WorldBossEntry as WorldBossEntry,
)
from idleonwikibot.models.enemies.bosses.boss_rules import BossRules as BossRules
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import (
    BossDetailRepo as BossDetailRepo,
)
from idleonwikibot.repos.enemies.bosses.boss_entry_repo import (
    BossEntryRepo as BossEntryRepo,
)
from idleonwikibot.repos.enemies.bosses.boss_entry_repo import (
    ShowdownsRepo as ShowdownsRepo,
)
from idleonwikibot.repos.enemies.bosses.boss_entry_repo import (
    WorldBossRepo as WorldBossRepo,
)
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import (
    BossRulesFacts as BossRulesFacts,
)
