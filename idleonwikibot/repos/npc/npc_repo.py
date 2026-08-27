"""Every NPC, its dialogue and its quests.

3.0 reached this with three regular expressions over the section's *text*,
because its reader handed sections over as strings: one to split the script on
`addDialogueFor`, one to split a script on `addLine_`, and one to pick the
key-value pairs out of each line's braces. 4.0's extractor evaluates the same
calls, so every line arrives as a named mapping and none of that is needed.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.common.component import Component, reward_kind
from idleonwikibot.models.npc.dialogue import CustomRequirement, DialogueLine, Quest
from idleonwikibot.models.npc.npc import Npc
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.npc.npc_head_repo import NpcHeadRepo
from idleonwikibot.repos.npc.quest_name_repo import QuestNameRepo

#: The `addLine_` kinds that are quests. The other three -- `None`, `LevelReq`
#: and `SpaceRequired` -- are dialogue that asks nothing.
QUEST_KINDS = frozenset({"addLine_Custom", "addLine_ItemsAndSpaceRequired"})

#: A custom requirement is four values: what it says, the target, how it
#: compares, and where it starts.
REQUIREMENT_WIDTH = 4


class NpcRepo(Repository[Npc]):
    """Every NPC, keyed by its spaced name.

    Two sections, because the game splits its dialogue across two script files.
    Measured on 1.20a: **122 NPCs, 1,551 lines and 346 quests**, and no NPC
    appears in both files.
    """

    sections = ("scripts.DialogueDefinitions", "scripts.DialogueDefinitions2")
    category = "Npc"

    heads: NpcHeadRepo
    quest_names: QuestNameRepo

    def build(self) -> None:
        for section in self.sections:
            for raw_name, lines in self.section(section).items():
                name = str(raw_name).replace("_", " ")
                self.add(name, self._npc(name, str(raw_name), lines))

    def _npc(self, name: str, internal_name: str, lines: Any) -> Npc:
        dialogue: list[DialogueLine] = []
        quests: list[Quest] = []
        for index, line in enumerate(lines):
            kind = str(line["kind"])
            args = line["args"][0]
            titled = self.quest_names.get(f"{name}{index}")
            dialogue.append(
                DialogueLine(
                    index=index,
                    kind=kind.removeprefix("addLine_"),
                    text=args["DialogueText"],
                    next_index=args["NextIndex"],
                    level_requirement=args.get("LevelReq"),
                    level_type=args.get("LevelType"),
                    quest_index=index if kind in QUEST_KINDS else None,
                    name=titled.name if titled else "",
                )
            )
            if kind in QUEST_KINDS:
                quests.append(self._quest(index, args, titled))
        return Npc(
            internal_name=internal_name,
            name=name,
            head=self.heads.get(name),
            dialogue=dialogue,
            quests=quests,
        )

    def _quest(self, index: int, args: Any, titled: Any) -> Quest:
        """One quest line. Requirements come from whichever shape it uses."""
        return Quest(
            index=index,
            internal_name=str(args.get("QuestName", "")),
            name=titled.name if titled else "",
            difficulty=titled.difficulty if titled else 0,
            text=args["DialogueText"],
            consume_items=args.get("ConsumeItems", False),
            inventory_spaces_needed=args.get("InventorySpacesNeeded", 0),
            no_space_index=args.get("NoSpaceIndex", 0),
            item_requirements=self._wanted_items(args),
            custom_requirements=self._conditions(index, args),
            rewards=self._rewards(index, args),
        )

    def _wanted_items(self, args: Any) -> list[Component]:
        """An `ItemsAndSpaceRequired` quest's shopping list.

        Not `_items`: that is the base class's ordered view, and shadowing it
        breaks at export time rather than here.
        """
        wanted = args.get("ItemTypeReq") or []
        counts = args.get("ItemNumReq") or []
        return [
            Component.model_validate(
                {"item": str(item), "quantity": count, "kind": reward_kind(str(item))}
            )
            for item, count in zip(wanted, counts, strict=False)
        ]

    def _conditions(self, index: int, args: Any) -> list[CustomRequirement]:
        """A `Custom` quest's conditions, already grouped four to a row."""
        found = []
        for position, entry in enumerate(args.get("CustomArray") or []):
            if len(entry) != REQUIREMENT_WIDTH:
                self.version.problem(
                    f"A custom quest at line {index} has a condition of "
                    f"{len(entry)} value(s) at position {position}; a condition "
                    f"is {REQUIREMENT_WIDTH}"
                )
                continue
            found.append(
                CustomRequirement(
                    description=entry[0],
                    target=entry[1],
                    comparison=str(entry[2]),
                    start=entry[3],
                )
            )
        return found

    def _rewards(self, index: int, args: Any) -> list[Component]:
        """A quest's rewards, read as item-then-quantity pairs.

        Every reward block on 1.20a is an even number of values. An odd one is
        reported and its trailing value dropped rather than paired with nothing.
        """
        raw = args.get("Rewards") or []
        if len(raw) % 2:
            self.version.problem(
                f"A quest at line {index} has {len(raw)} reward values, which is "
                f"not a whole number of item-and-quantity pairs"
            )
        return [
            Component.model_validate(
                {
                    "item": str(raw[at]),
                    "quantity": raw[at + 1],
                    "kind": reward_kind(str(raw[at])),
                }
            )
            for at in range(0, len(raw) - 1, 2)
        ]
