"""How each world's achievement task counts, and the count each world's task can reach.

The reader is checked on a snippet written the way the minified bundle writes
it; the counts on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.account.achievements.achievement_tasks import ACHIEVEMENT_TASKS
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.tasks.tasks import Tasks

LOOP = ('for(e=0;420>e;){var t=e++;-1==a.engine.getGameAttribute("AchieveReg")[t]'
        '&&"FILLERZZZ_ACH"!=a.engine.getGameAttribute("CustomLists").h.RegAchieves[t][0]'
        '&&w._customBlock_TaskProgress(Math.floor(t/70),7,"add",1)}')


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{{body}}}".encode()
    return table(ACHIEVEMENT_TASKS.read(parse(source).root_node, source))


def test_the_count_its_block_its_loop_and_its_filler() -> None:
    assert read(LOOP) == {"task": 7, "per_world": 70, "counted": 420, "skipped": "FILLERZZZ_ACH"}


def test_a_count_without_the_completed_test_is_refused() -> None:
    with pytest.raises(FactNotFound, match="matched 0 times"):
        read(LOOP.replace('-1==a.engine.getGameAttribute("AchieveReg")[t]&&', ""))


def test_each_world_s_achievement_task_counts_its_world(cut: Callable[..., Version]) -> None:
    rows = Tasks(Source.for_version(build := cut()), build.version).task_rows()
    counts = {row["world_name"]: row["achievements"] for row in rows if "achievements" in row}
    assert counts["Blunder Hills"] == 63
    assert counts["Frostbite Tundra"] == 50
