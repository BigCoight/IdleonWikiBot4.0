"""The post office's rewards, their odds run from the game's own pick."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from idleonwikibot.core.extract.arithmetic import real, whole
from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.core.logic.run_statements import every_draw, run_statements
from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_2.post_office.post_office_rewards import (
    POST_OFFICE_REWARDS,
    PostOfficeRewardsRecord,
)
from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.world_2.post_office.post_office_order import PostOfficePart
from idleonwikibot.models.world_2.post_office.post_office_reward import PostOfficeReward
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.post_office.post_office_order_repo import (
    REWARDS,
    PostOfficeOrderRepo,
)

SECTION = "PostOfficePossibleOrders"

#: The key the pick is made under: a completed order.
COMPLETE = "Complete"

#: The most shipments searched for a reward to come on offer. The last reward
#: of the slowest box comes on offer at 370.
MOST_SHIPMENTS = bot_parameter(1_000_000, why="a bound, step or probe of the bot's own search, not a value of the game")

#: A reward line's column the pick compares the attempt with.
THROWN_BACK = section_column(2)


class PostOfficeRewardRepo(Repository[PostOfficeReward]):
    """One row per reward of every box, keyed ``<box>:<position>``.

    The pick is ``OfficeboxOrders``' own loop, run by
    :func:`core.logic.run_statements.every_draw` once per sequence of draws;
    the shipments a reward needs are the least that raise the draw's upper
    bound to its position. The box's shipments made are
    ``PostOfficeInfo[1][box][0]``; nothing else the loop reads is the player's.
    """

    box_rows = GroupedSection(TextRows, SECTION)
    place = Place("Post Office")

    orders: PostOfficeOrderRepo

    def build(self) -> None:
        pick = self.fact(POST_OFFICE_REWARDS)
        if pick is None:
            return
        lists = self.version.section_read_by_rules(SECTION)
        for box, (name, one) in enumerate(self.orders.items()):
            try:
                self._box(pick, lists, box, name, one.rewards)
            except RuleRefused as error:
                self.refused(f"{POST_OFFICE_REWARDS.name} {name}", error)

    def _box(
        self, pick: PostOfficeRewardsRecord, lists: GameValue, box: int, name: str, rewards: list[PostOfficePart]
    ) -> None:
        """Every reward of one box: when it comes on offer, and one pick's chance of it."""

        def offered(shipped: int) -> float:
            bindings = _bindings(lists, len(self.box_rows), box, shipped)
            return real(run_rule(pick.offered, pick.inputs, (COMPLETE, box), bindings))

        def reaches(at: int) -> Callable[[int], bool]:
            return lambda shipped: offered(shipped) >= at

        least = [
            least_whole(reaches(at), 0, MOST_SHIPMENTS) for at in range(1, len(rewards) + 1)
        ]
        everything = least[-1] if least else None
        if everything is None:
            raise RuleRefused(f"its last reward is not on offer by {MOST_SHIPMENTS} shipments")

        def picked(draw: Any) -> int:
            bindings = _bindings(lists, len(self.box_rows), box, everything, draw)
            return whole(run_statements(
                pick.statements, pick.picked, pick.inputs, (COMPLETE, box), bindings))

        chances: dict[int, float] = {}
        for chance, position in every_draw(picked):
            chances[position] = chances.get(position, 0.0) + chance
        for position, reward in enumerate(rewards, start=1):
            self.add(f"{name}:{position}", PostOfficeReward(
                box=name, position=position, item=reward.item, quantity=reward.base,
                thrown_back=int(self.box_rows[box].rows[REWARDS].values[position][THROWN_BACK]),
                least_shipments=int(least[position - 1] or 0),
                chance=chances.get(position, 0.0),
            ))


def _bindings(lists: GameValue, count: int, box: int, shipped: int, draw: Any = None) -> dict[str, Any]:
    """What the pick reads: the boxes' lists (``count`` of them), the box's shipments made, and the draw."""
    made = [[0, 0] for _ in range(count)]
    made[box] = [shipped, 0]
    bindings: dict[str, Any] = {
        "CustomLists": {"h": {SECTION: lists}},
        "PostOfficeInfo": [[], made],
        "DNSM": {"h": {}},
    }
    if draw is not None:
        bindings["random.randomInt(...)"] = draw
    return bindings
