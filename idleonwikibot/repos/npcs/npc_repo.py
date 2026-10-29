"""Every NPC, its dialogue, its quests, and the maps that place it.

Reached without a single regular expression. A reader that hands sections over
as strings needs three -- one to split the script on `addDialogueFor`, one to
split a script on `addLine_`, one to pick the key-value pairs out of each line's
braces. The extractor evaluates the same calls instead, so every line arrives as
a named mapping.

The placement is a join, not a reading. Two of the game's own sources say where
an NPC is and this module is where they meet; neither is allowed to correct the
wiki's declared location, and neither is allowed to be quietly merged into the
other -- see `PlacementEvidence`.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.game_values import listed, records
from idleonwikibot.models._core.common.component import Component, reward_kind
from idleonwikibot.models.npcs.dialogue import DialogueLine, NpcCustomRequirement, Quest
from idleonwikibot.models.npcs.npc import Npc
from idleonwikibot.models.npcs.npc_place import NpcPlace, PlacementEvidence
from idleonwikibot.overrides.constants.npcs import REQUIREMENT_WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.map_scene_repo import MapSceneRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.npcs.npc_head_repo import NpcHeadRepo
from idleonwikibot.repos.npcs.quests.account_wide_quest_repo import AccountWideQuestRepo
from idleonwikibot.repos.npcs.quests.main_quest_repo import MainQuestRepo
from idleonwikibot.repos.npcs.quests.quest_name_repo import QuestNameRepo

#: The `addLine_` kinds that are quests. The other three -- `None`, `LevelReq`
#: and `SpaceRequired` -- are dialogue that asks nothing.
QUEST_KINDS = frozenset({"addLine_Custom", "addLine_ItemsAndSpaceRequired"})

#: A custom requirement is four values: what it says, the target, how it
#: compares, and where it starts.

#: The decoded map files, one entry per map the game ships. Read by name rather
#: than through `MapLayoutRepo`, which cannot be built for a capture extracted
#: before the map reader existed: an NPC's dialogue must not stop arriving
#: because a section a later patch added is missing.
MAPS_SECTION = "_maps"

#: What the resource table calls the actor type every NPC is drawn as. The
#: type's own name is the whole claim -- an id is a number a rebuild can move,
#: and no other actor type in any map carries an NPC's name.
NPC_ACTOR = "NPCs"


class NpcRepo(Repository[Npc]):
    """Every NPC, keyed by its spaced name.

    Two sections, because the game splits its dialogue across two script files.
    Measured on 1.20a: **122 NPCs, 1,551 lines and 346 quests**, and no NPC
    appears in both files.
    """

    sections = ("scripts.DialogueDefinitions", "scripts.DialogueDefinitions2")
    place = Place("NPCs")

    heads: NpcHeadRepo
    account_wide: AccountWideQuestRepo
    main_quests: MainQuestRepo
    quest_names: QuestNameRepo
    map_names: MapNameRepo
    scenes: MapSceneRepo

    def build(self) -> None:
        placed = self._placements()
        marks = self._marked()
        for section in self.sections:
            for raw_name, lines in self.section(section).items():
                name = str(raw_name).replace("_", " ")
                internal_name = str(raw_name)
                self.add(
                    name,
                    self._npc(
                        name,
                        internal_name,
                        lines,
                        placed.get(internal_name, []),
                        marks,
                    ),
                )

    # ------------------------------------------------------------------
    # Where an NPC stands. Two sources, kept apart to the last line.
    # ------------------------------------------------------------------

    def _placements(self) -> dict[str, list[NpcPlace]]:
        """Every map each name is placed in, keyed by internal NPC name.

        Built once for the whole repository rather than per NPC: both sources
        are indexed the wrong way round for a single lookup, and asking either
        of them 121 times reads every map file 121 times.

        The two are unioned and never reconciled. Where they name different
        maps for one NPC -- which happens twice -- both maps are listed, because
        nothing here knows which the game meant and a field that silently picks
        one is worse than one that admits both.
        """
        by_actor = self._standing_on_a_map()
        by_table = self._named_as_a_map_s_own()
        found: dict[str, list[NpcPlace]] = {}
        for who in sorted(set(by_actor) | set(by_table)):
            standing, named = by_actor.get(who, []), by_table.get(who, [])
            found[who] = [
                NpcPlace(
                    internal_name=where,
                    name=self._shown_as(where),
                    evidence=_evidence(where in standing, where in named),
                )
                # Actors first, in map order, then the maps only the table
                # names. Two orders concatenated is still one stable order,
                # and it puts the stronger evidence at the front of the row.
                for where in [*standing, *(one for one in named if one not in standing)]
            ]
        return found

    def _standing_on_a_map(self) -> dict[str, list[str]]:
        """Maps holding an NPC actor the map's own behaviour names, by NPC.

        The map file says an NPC actor stands at a position and says nothing
        about which NPC; the map's compiled behaviour names it. Absent
        altogether from a capture taken before the map files were decoded, which
        costs this half of the answer and reports nothing: a section a later
        patch added is not a fault in an earlier build.
        """
        if not self.version.has_section(MAPS_SECTION):
            return {}
        payload = self.version.section(MAPS_SECTION)
        if not isinstance(payload, dict):
            self.version.problem(
                f"{MAPS_SECTION} is not the object this expects, so no NPC "
                f"could be placed by a map's own actors"
            )
            return {}
        found: dict[str, list[str]] = {}
        for row in records(payload.get("maps") or [], f"{MAPS_SECTION} maps"):
            where = str(row["name"])
            for actor in records(row.get("actors") or [], f"{MAPS_SECTION} {where} actors"):
                if actor.get("typeName") != NPC_ACTOR:
                    continue
                for who in listed(actor.get("animationFromCode") or [], f"{MAPS_SECTION} {where} actor"):
                    standing = found.setdefault(str(who), [])
                    if where not in standing:
                        standing.append(where)
        return found

    def _named_as_a_map_s_own(self) -> dict[str, list[str]]:
        """Maps whose main-NPC row names an NPC, by NPC.

        The table is joined to the maps by position, and the padded slots name
        the game's own padding, so they resolve to no map and drop out here
        rather than being filtered by their value. Values that are not NPCs at
        all -- monster ids, `Nothing` -- key nothing in this repository and
        never reach a row.
        """
        maps = {one.id: one.internal_name for one in self.map_names.by_key.values()}
        found: dict[str, list[str]] = {}
        for scene in self.scenes.as_list:
            where = maps.get(scene.map_index)
            if where is None or not scene.main_npc:
                continue
            named = found.setdefault(scene.main_npc, [])
            if where not in named:
                named.append(where)
        return found

    def _shown_as(self, internal_name: str) -> str:
        """What the game displays a map as, or nothing where it names it none.

        Four of the map files the game ships have no row in the name table.
        Empty is the honest answer for those and the model says so; inventing
        one from the internal name would publish `xSpaceE1` as a place.
        """
        found = self.map_names.get(internal_name)
        return found.name if found else ""

    def _npc(
        self,
        name: str,
        internal_name: str,
        lines: Any,
        places: list[NpcPlace],
        marks: tuple[set[tuple[str, int]], set[tuple[str, int]]],
    ) -> Npc:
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
                quests.append(self._quest(index, args, titled, name, marks))
        # A level gate is the line the NPC says until the level is reached; it
        # leads (NextIndex), through any lines that ask nothing, to the quest it gates.
        gates = {}
        for one in dialogue:
            if one.kind != "LevelReq" or one.level_requirement is None:
                continue
            at, seen = int(one.next_index), set()
            while 0 <= at < len(dialogue) and dialogue[at].kind == "None" and at not in seen:
                seen.add(at)
                at = int(dialogue[at].next_index)
            gates[at] = one
        quests = [quest.model_copy(update={"level_requirement": gates[quest.index].level_requirement,
                                           "level_type": gates[quest.index].level_type})
                  if quest.index in gates else quest for quest in quests]
        return Npc(
            internal_name=internal_name,
            name=name,
            head=self.heads.for_npc(name),
            dialogue=dialogue,
            quests=quests,
            derived_maps=places,
        )

    def _quest(
        self,
        index: int,
        args: Any,
        titled: Any,
        npc: str,
        marks: tuple[set[tuple[str, int]], set[tuple[str, int]]],
    ) -> Quest:
        """One quest line. Requirements come from whichever shape it uses.

        Two facts are carried in from tables of their own, because both are
        about this quest and neither is on this row: whether finishing it
        counts for the account, and whether it is a main-story step. Both are
        keyed by the NPC and the dialogue index, which is what `index` is.
        """
        return Quest(
            index=index,
            account_wide=(npc, index) in marks[0],
            main_story=(npc, index) in marks[1],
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

    def _marked(self) -> tuple[set[tuple[str, int]], set[tuple[str, int]]]:
        """Which `(npc, dialogue index)` pairs are account-wide, and main story.

        **Both tables belong to a later patch.** `AccountWideQuests` is in
        neither of the oldest builds this archive holds, and a repository that
        reads a section its capture has not got refuses the whole build -- so
        depending on them unguarded would lose every NPC of every early
        capture, to set two flags. Absent means neither flag, which is what
        those builds meant.

        The join is the NPC and the dialogue index, which are the two columns
        `AccountWideQuests` carries and the numbers `MainQuests`' middle list
        holds. **Its own key is not the join**: that counts the NPC's quests,
        and `Potti1` is the first quest of an NPC whose quests sit at dialogue
        indices 3, 6, 9 and so on.

        Gathered once rather than searched per quest -- 96 and 57 rows against
        347 quests -- because the answer does not move while a build is read.
        """
        wide: set[tuple[str, int]] = set()
        if self.account_wide.sections_present():
            wide = {
                (str(row.npc), int(row.quest_index)) for _key, row in self.account_wide.items()
            }
        story: set[tuple[str, int]] = set()
        if self.main_quests.sections_present():
            story = {
                (str(row.npc).replace("_", " "), int(step))
                for _key, row in self.main_quests.items()
                for step in row.main_story
            }
        return wide, story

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

    def _conditions(self, index: int, args: Any) -> list[NpcCustomRequirement]:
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
                NpcCustomRequirement(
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


def _evidence(standing: bool, named: bool) -> PlacementEvidence:
    """Which sources put an NPC on one map.

    Called only for a map at least one of them names, so the both-false case
    cannot arise; asserting it here rather than returning a fourth "neither"
    member keeps a placement nothing vouches for from being representable.
    """
    if standing and named:
        return PlacementEvidence.Both
    return PlacementEvidence.Actor if standing else PlacementEvidence.Main
