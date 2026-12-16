"""Every repository at Tesseract and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.tiered_upgrade import TesseractUpgrade as TesseractUpgrade
from idleonwikibot.models.world_6.tesseract.tesseract_rules import (
    TesseractRules as TesseractRules,
)
from idleonwikibot.repos.world_6.tesseract.tesseract_rules_repo import (
    TesseractRulesRepo as TesseractRulesRepo,
)
from idleonwikibot.repos.world_6.tesseract.tesseract_upgrade_repo import (
    TesseractUpgradeRepo as TesseractUpgradeRepo,
)
