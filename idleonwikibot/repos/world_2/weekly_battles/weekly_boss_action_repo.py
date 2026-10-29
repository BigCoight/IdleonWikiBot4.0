"""Weekly boss actions."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.weekly_battles.weekly_boss_action import (
    WeeklyBossAction,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class WeeklyBossActionRepo(Repository[WeeklyBossAction]):
    actions = Section(Texts, "WeeklyACTION")
    place = Place("Weekly Battles")

    def build(self) -> None:
        for index, entry in self.actions.items():
            row = entry.values
            if len(row) < 4:
                self.version.problem(f"WeeklyACTION row {index}: only {len(row)} columns")
                continue
            # `(ATTACK)_You_swing_wildly` -- the game separates words with
            # underscores, so the closing bracket is the reliable split point.
            kind, _, description = row[0].partition(")")
            try:
                action = WeeklyBossAction.model_validate({
                    "action_type": kind.lstrip("("),
                    "description": description,
                    "scaling": row[1],
                    "max": row[2],
                    "key": row[3],
                })
            except ValueError as error:
                self.version.problem(f"WeeklyACTION row {index}: {error}")
                continue
            self.add(str(index), action)
