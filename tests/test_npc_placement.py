"""Tests for where an NPC stands.

Two of the game's sources place an NPC and the wiki declares a location, and the
whole point of the join is that it never lets any of the three overwrite another.
Most of what is checked here is therefore what the code refuses to do.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.tools.reports import npc_places
from idleonwikibot.models.npc.npc_place import PlacementEvidence
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.version import Version

BuildVersion = Callable[..., Version]


def actor(*named: str, type_name: str = "NPCs") -> dict[str, Any]:
    """One thing standing on a map, as the decoded map file writes it."""
    return {
        "typeId": 83,
        "instanceId": 1,
        "name": "NPCs 1",
        "x": 0,
        "y": 0,
        "layerId": 0,
        "orderInLayer": 0,
        "typeName": type_name,
        "animationFromCode": list(named),
    }


def game_map(name: str, *actors: dict[str, Any]) -> dict[str, Any]:
    return {"id": 0, "name": name, "width": 100, "height": 100, "actors": list(actors)}


def script(name: str) -> dict[str, Any]:
    """One NPC with one line of dialogue, which is all a placement needs."""
    return {name: [{"kind": "addLine_None", "args": [{"DialogueText": "", "NextIndex": 0}]}]}


@pytest.fixture
def build(tmp_path: Path) -> BuildVersion:
    """A capture holding only what a placement is worked out from."""

    def make(
        *,
        npcs: list[str],
        maps: list[dict[str, Any]] | None = None,
        map_names: list[str] | None = None,
        shown_as: list[str] | None = None,
        main_npcs: list[str] | None = None,
    ) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        sections: dict[str, Any] = {
            "scripts.DialogueDefinitions": {
                key: value for one in npcs for key, value in script(one).items()
            },
            "scripts.DialogueDefinitions2": {},
            "SceneNPCquestInfo": [],
            "SceneNPCquestOrder": [],
            "QuestsToRECLAIM": [],
            "RANDOlist": [],
            "MapName": map_names or [],
            "MapDispName": shown_as or map_names or [],
            "MapMainNPC": main_npcs or [],
            "MapAFKtargetSide": [],
            "SceneTransitions": [],
            "SceneNPCnodes": [],
        }
        if maps is not None:
            sections["_maps"] = {"maps": maps, "problems": {}}
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )
        return Version("1.00", tmp_path)

    return make


class TestWhatThePlacementHolds:
    def test_an_npc_in_two_maps_keeps_both(self, build: BuildVersion) -> None:
        # Eight NPCs on 1.20d stand in more than one map and `Clown` in three.
        # A single-valued field, or a list that stopped at the first map found,
        # would publish one of the three and look exactly as correct.
        version = build(
            npcs=["Clown"],
            maps=[
                game_map("GrasslandaTown", actor("Clown")),
                game_map("zFishingD", actor("Clown")),
            ],
            map_names=["GrasslandaTown", "zFishingD"],
            shown_as=["Blunder Hills", "YumYum Islands"],
        )
        clown = NpcRepo.load(version).require("Clown")
        assert [one.internal_name for one in clown.derived_maps] == [
            "GrasslandaTown",
            "zFishingD",
        ]
        assert [one.name for one in clown.derived_maps] == [
            "Blunder Hills",
            "YumYum Islands",
        ]

    def test_an_npc_no_map_places_gets_an_empty_list(self, build: BuildVersion) -> None:
        # Nine of the 121 are placed by nothing, six of them seasonal event
        # NPCs that declare a location anyway. A nearest guess for those is the
        # failure this field exists to avoid.
        version = build(npcs=["Giftmas_Blobulyte"], maps=[], map_names=[])
        assert NpcRepo.load(version).require("Giftmas Blobulyte").derived_maps == []

    def test_a_map_the_name_table_does_not_name_keeps_its_placement(
        self, build: BuildVersion
    ) -> None:
        # Four map files ship with no row in the name table, and `Capital P`
        # stands in one of them. Falling back to the internal name would
        # publish `xSpaceE1` as a place; dropping the entry would lose a real
        # placement.
        version = build(
            npcs=["Capital_P"],
            maps=[game_map("xSpaceE1", actor("Capital_P"))],
            map_names=[],
        )
        placed = NpcRepo.load(version).require("Capital P").derived_maps
        assert [(one.internal_name, one.name) for one in placed] == [("xSpaceE1", "")]

    def test_an_actor_that_is_not_an_npc_places_nobody(
        self, build: BuildVersion
    ) -> None:
        # The claim is the actor type's own name. Reading every actor's animation
        # would let a scenery sprite that happens to share an NPC's name place it.
        version = build(
            npcs=["Clown"],
            maps=[game_map("GrasslandaTown", actor("Clown", type_name="Scenery"))],
            map_names=["GrasslandaTown"],
        )
        assert NpcRepo.load(version).require("Clown").derived_maps == []


class TestTheTwoSourcesStayApart:
    def test_a_map_only_the_table_names_is_marked_as_such(
        self, build: BuildVersion
    ) -> None:
        # 19 placements come from the main-NPC table alone. It is a shipped
        # table naming a map's headline NPC, not a census of who stands where --
        # a fifth of its values are monster ids -- so it must never read as an
        # actor standing on the map.
        version = build(
            npcs=["Forest_Soul"],
            maps=[game_map("ForestA")],
            map_names=["ForestA"],
            shown_as=["Forest Outskirts"],
            main_npcs=["Forest_Soul"],
        )
        placed = NpcRepo.load(version).require("Forest Soul").derived_maps
        assert [one.evidence for one in placed] == [PlacementEvidence.Main]

    def test_the_two_agreeing_is_recorded_as_both(self, build: BuildVersion) -> None:
        version = build(
            npcs=["Woodsman"],
            maps=[game_map("GrasslandsA", actor("Woodsman"))],
            map_names=["GrasslandsA"],
            shown_as=["Spore Meadows"],
            main_npcs=["Woodsman"],
        )
        placed = NpcRepo.load(version).require("Woodsman").derived_maps
        assert [one.evidence for one in placed] == [PlacementEvidence.Both]

    def test_the_two_disagreeing_keeps_both_maps(self, build: BuildVersion) -> None:
        # `Toadstall` stands in Dungeon1 and GrasslandsE and the table names
        # ColosseumA. Nothing here knows which the game meant, so all three are
        # listed and the actor's maps come first.
        version = build(
            npcs=["Toadstall"],
            maps=[
                game_map("Dungeon1", actor("Toadstall")),
                game_map("ColosseumA"),
            ],
            map_names=["Dungeon1", "ColosseumA"],
            main_npcs=["", "Toadstall"],
        )
        placed = NpcRepo.load(version).require("Toadstall").derived_maps
        assert [(one.internal_name, one.evidence) for one in placed] == [
            ("Dungeon1", PlacementEvidence.Actor),
            ("ColosseumA", PlacementEvidence.Main),
        ]

    def test_a_capture_with_no_decoded_maps_still_builds_its_npcs(
        self, build: BuildVersion
    ) -> None:
        # The map files were not decoded before the reader for them existed, so
        # 50 of the archive's captures have no `_maps` section. That costs the
        # actor half of the answer and nothing else: an NPC's dialogue must not
        # stop arriving because a section a later patch added is missing.
        version = build(
            npcs=["Woodsman"],
            map_names=["GrasslandsA"],
            shown_as=["Spore Meadows"],
            main_npcs=["Woodsman"],
        )
        woodsman = NpcRepo.load(version).require("Woodsman")
        assert woodsman.dialogue
        assert [one.evidence for one in woodsman.derived_maps] == [
            PlacementEvidence.Main
        ]


class TestTheDeclarationIsLeftAlone:
    def test_a_disagreement_is_kept_rather_than_resolved(
        self, extracted: Callable[..., Version]
    ) -> None:
        # `Trappers Folly` against `Trappers Folley` is the developer's own
        # inconsistency and nothing in the data says which was meant. Correcting
        # either direction publishes a confident answer that half the time is
        # the wrong one; five NPCs are in this position on 1.20d.
        found = npc_places.gather(extracted("1.20d"))
        by_name = {one.npc.name: one for one in found.disagreements}
        hunt = by_name["Lord of the Hunt"]
        assert hunt.declared == "Trappers Folly"
        assert hunt.shown == ["Trappers Folley"]
        assert hunt.npc.head is not None
        assert hunt.npc.head.location == "Trappers Folly"

    def test_the_placement_never_writes_the_declared_location(
        self, extracted: Callable[..., Version]
    ) -> None:
        # The declared field is the only surviving record of a wiki scrape
        # nothing can regenerate, and 30 NPCs have none. A join that filled the
        # blanks in would destroy the distinction between what is known and what
        # was worked out.
        npcs = NpcRepo.load(extracted("1.20d")).by_key.values()
        placed_but_undeclared = [
            one
            for one in npcs
            if one.derived_maps and not (one.head.location if one.head else "")
        ]
        # `npc_heads.toml` is keyed by the NPC's name, not its page's title, and
        # records a location wherever the wiki's page states one; the wiki's
        # placeholder `Unknown` is not recorded. On 1.20d that leaves 21 placed
        # NPCs with none. The locations recorded for Coral Kid, D. Coral,
        # Glimbo, Masterius and Zenelith each agree with the map the game
        # places them on.
        assert len(placed_but_undeclared) == 21
        assert all(one.derived_maps for one in placed_but_undeclared)


class TestTheReport:
    def test_the_five_disagreements_are_on_the_page(
        self, extracted: Callable[..., Version]
    ) -> None:
        page = npc_places.render(npc_places.gather(extracted("1.20d")))
        assert "## The 5 disagreements" in page
        for name in (
            "Lord of the Hunt",
            "Telescope",
            "Secretkeeper",
            "Meel",
            "Obol Altar",
        ):
            assert f"| {name} |" in page

    def test_both_spellings_survive_side_by_side(
        self, extracted: Callable[..., Version]
    ) -> None:
        # A page that printed only the map's name would resolve the
        # disagreement by omission, which is the same wrong answer as
        # correcting the field.
        page = npc_places.render(npc_places.gather(extracted("1.20d")))
        assert "`Trappers Folly`" in page
        assert "`Trappers Folley`" in page
