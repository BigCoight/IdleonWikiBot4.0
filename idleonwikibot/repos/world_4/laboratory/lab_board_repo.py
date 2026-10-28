"""The Laboratory's mainframe board as its screen lays it out, and every node and jewel on it."""

from __future__ import annotations

from idleonwikibot.facts.world_4.laboratory.lab_board import LAB_BOARD
from idleonwikibot.models.world_4.laboratory.lab_board import LabBoardSpot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.laboratory.lab_bonus_repo import LabBonusRepo
from idleonwikibot.repos.world_4.laboratory.lab_jewels.lab_jewel_repo import LabJewelRepo


class LabBoardSpotRepo(Repository[LabBoardSpot]):
    """One row per node, then per jewel, keyed ``node <n>`` and ``jewel <n>``.

    Positions come from `LabBonusRepo` and `LabJewelRepo`, measured from the
    background's corner; ranges from the ``lab_board`` code fact.
    """

    place = Place("Laboratory", plumbing=True)

    nodes: LabBonusRepo
    jewels: LabJewelRepo

    def build(self) -> None:
        board = self.fact(LAB_BOARD)
        if board is None:
            return
        top = board.background_y
        for one in self.nodes.as_list:
            number = int(one.number)
            self.add(f"node {number}", LabBoardSpot(
                kind="node", number=number, name=str(one.name), x=int(one.x), y=int(one.y) - top,
                range=board.node_ranges.get(str(number), board.base_range), fixed=str(number) in board.node_ranges))
        for number, jewel in enumerate(self.jewels.as_list):
            self.add(f"jewel {number}", LabBoardSpot(
                kind="jewel", number=number, name=str(jewel.name), x=int(jewel.x), y=int(jewel.y) - top,
                range=board.jewel_ranges.get(str(number), board.base_range), fixed=str(number) in board.jewel_ranges))
