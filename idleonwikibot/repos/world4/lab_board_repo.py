"""The Laboratory's mainframe board as its screen lays it out, and every node and jewel on it."""

from __future__ import annotations

from idleonwikibot.models.world4.lab_board import LabBoard, LabBoardSpot, LabRing
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.world4.lab_bonus_repo import LabBonusRepo
from idleonwikibot.repos.world4.lab_jewel_repo import LabJewelRepo

FACT = "lab_board"

#: The one row.
ONLY = "board"


class LabBoardRepo(Repository[LabBoard]):
    """One row, ``board``, from the ``lab_board`` code fact."""

    sections = (FACTS,)
    category = "Worlds/4"

    def build(self) -> None:
        fact = code_fact(self, FACT)
        if fact is None:
            return
        self.add(ONLY, LabBoard(
            node_ranges=fact["nodeRanges"], jewel_ranges=fact["jewelRanges"], base_range=fact["baseRange"],
            ring=LabRing(**fact["ring"]), node_frame=fact["nodeFrame"], node_inset=fact["nodeInset"],
            jewel_offset=fact["jewelOffset"], background_y=fact["backgroundY"], prism_y=fact["prismY"],
        ))


class LabBoardSpotRepo(Repository[LabBoardSpot]):
    """One row per node, then per jewel, keyed ``node <n>`` and ``jewel <n>``.

    Positions come from `LabBonusRepo` and `LabJewelRepo`, measured from the
    background's corner; ranges from `LabBoardRepo`.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    boards: LabBoardRepo
    nodes: LabBonusRepo
    jewels: LabJewelRepo

    def build(self) -> None:
        board = self.boards.get(ONLY)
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
