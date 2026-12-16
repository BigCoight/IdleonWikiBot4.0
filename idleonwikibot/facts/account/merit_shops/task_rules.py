"""The merits a task's tier gives, and the task trophies an unlock needs."""

from __future__ import annotations

from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.repos._core.places import Place

TASK_RULES = rules_fact(
    "task_rules", "TaskStuff", ("MeritsGiven", "UnlockPtsFORMULA"),
    "the merits a task's tier gives (by the tier from 0), and the task trophies an unlock needs (by the unlock from 1)",
    place=Place("Tasks"),
)
