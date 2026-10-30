"""Every repository at Tasks and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.account.tasks.task import Task as Task
from idleonwikibot.models.account.tasks.task_unlock import TaskUnlocks as TaskUnlocks
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo as TaskRepo
from idleonwikibot.repos.account.tasks.task_unlock_repo import (
    TaskUnlockRepo as TaskUnlockRepo,
)
