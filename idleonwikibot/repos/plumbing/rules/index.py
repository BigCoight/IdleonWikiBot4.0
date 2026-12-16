"""Every repository at Rules and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.max_level_rules import MaxLevelRules as MaxLevelRules
from idleonwikibot.models._core.max_level_rules import VaultMost as VaultMost
from idleonwikibot.models.plumbing.rules.cost_rule import CostRule as CostRule
from idleonwikibot.models.plumbing.rules.organic_labels import (
    OrganicLabels as OrganicLabels,
)
from idleonwikibot.models.plumbing.rules.upgrade_caps import UpgradeCaps as UpgradeCaps
from idleonwikibot.repos.plumbing.rules.cost_rule_repo import CostRuleRepo as CostRuleRepo
from idleonwikibot.repos.plumbing.rules.max_level_rules_facts import (
    MaxLevelRulesFacts as MaxLevelRulesFacts,
)
from idleonwikibot.repos.plumbing.rules.organic_labels_facts import (
    OrganicLabelsFacts as OrganicLabelsFacts,
)
from idleonwikibot.repos.plumbing.rules.upgrade_caps_facts import (
    UpgradeCapsFacts as UpgradeCapsFacts,
)
from idleonwikibot.repos.plumbing.rules.vault_most_facts import (
    VaultMostFacts as VaultMostFacts,
)
