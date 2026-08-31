"""How the runs a loop walks cut a save container up, and where they do not."""

from __future__ import annotations

from idleonwikibot.core.extract.blocks import partitions

#: `save.TowerInfo`'s five runs on 1.20d, the worked example the whole block
#: finding rests on. Three blocks of 27 against a shipped table of 27 rows, two
#: small ones, and a real save holding 93.
TOWER = {
    ("TowerInfo", 0, 26): 16,
    ("TowerInfo", 27, 53): 2,
    ("TowerInfo", 54, 61): 7,
    ("TowerInfo", 62, 65): 7,
    ("TowerInfo", 66, 92): 4,
}


def test_disjoint_runs_are_the_blocks() -> None:
    found = partitions(TOWER, {}, {"TowerInfo": 93})["TowerInfo"]
    assert found.shape == "[0..26] [27..53] [54..61] [62..65] [66..92]"
    assert found.widths == (27, 27, 8, 4, 27)


def test_tiling_to_a_real_saves_length_is_the_corroboration() -> None:
    # The save was written by the server, so a container the loops tile to
    # exactly its length is corroborated by something the bundle did not
    # produce. It is the only evidence here that comes from outside.
    assert partitions(TOWER, {}, {"TowerInfo": 93})["TowerInfo"].matches_a_save
    assert not partitions(TOWER, {}, {"TowerInfo": 120})["TowerInfo"].matches_a_save


def test_a_container_no_save_reaches_is_neither_corroborated_nor_refuted() -> None:
    found = partitions(TOWER)["TowerInfo"]
    assert found.tiles
    assert found.held is None
    assert not found.matches_a_save


def test_runs_that_only_nest_are_one_region_read_to_several_depths() -> None:
    # `MonsterAlive` is walked from slot 1 to each of 31 stopping points. The
    # blocks come out narrow and numerous, which is the honest shape: naming any
    # of them a feature would be naming the depth a loop happened to stop at.
    runs = {
        ("MonsterAlive", 1, 2): 4,
        ("MonsterAlive", 1, 3): 5,
        ("MonsterAlive", 1, 5): 6,
    }
    found = partitions(runs)["MonsterAlive"]
    assert found.shape == "[1..2] [3..3] [4..5]"
    assert found.runs == 3


def test_slots_below_the_first_run_are_a_gap_and_not_a_tiling() -> None:
    # `FarmUpg` walks 20 to 79 and the container holds 100. Counting the gap
    # from the first run rather than from 0 would report it as tiling a
    # container it walks four fifths of.
    found = partitions({("FarmUpg", 20, 79): 2}, {}, {"FarmUpg": 100})["FarmUpg"]
    assert not found.tiles
    assert [(gap.first, gap.last) for gap in found.gaps] == [(0, 19)]


def test_a_gap_says_how_much_of_it_the_bundle_reaches_one_slot_at_a_time() -> None:
    # This is what makes a gap a result rather than a silence. `Divinity[0..11]`
    # is a hole in the runs and every slot in it is spelled at a literal index
    # elsewhere -- nothing is missing, the loops just do not walk it. A gap with
    # nothing spelled is the ceiling in the small.
    runs = {("Divinity", 12, 23): 8}
    reached = {"Divinity": set(range(12))}
    gap = partitions(runs, reached, {"Divinity": 40})["Divinity"].gaps[0]
    assert (gap.width, gap.spelled, gap.unreached) == (12, 12, 0)

    empty = partitions(runs, {"Divinity": set()})["Divinity"].gaps[0]
    assert (empty.width, empty.spelled, empty.unreached) == (12, 0, 12)


def test_a_hole_between_two_runs_is_a_gap_as_much_as_a_missing_prefix() -> None:
    # `CogOrder` walks 0..108 and then 228..251, and the 119 slots between are
    # reached by nothing at all. A partition that only looked at the ends would
    # call this container tiled.
    runs = {("CogOrder", 0, 108): 4, ("CogOrder", 228, 251): 7}
    found = partitions(runs, {}, {"CogOrder": 252})["CogOrder"]
    assert [(gap.first, gap.last) for gap in found.gaps] == [(109, 227)]
    assert found.top == 251
    assert not found.matches_a_save
