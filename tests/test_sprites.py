"""Cutting sprite sheets into animations.

The subject here is the grid: it is the one thing about a sprite sheet the game
does not ship, so it is the one thing that can be wrong.
"""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Any

import pytest
from PIL import Image

from idleonwikibot.core.export.images import Category
from idleonwikibot.core.sprites import animate, transparent_gif
from idleonwikibot.core.sprites.audit import Verdict, audit, choose
from idleonwikibot.core.sprites.grid import Grid, candidates
from idleonwikibot.core.sprites.grouping import sprite_folder
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.sprites.export import SpriteExport
from idleonwikibot.core.store.sprites.find import find_sheets
from idleonwikibot.core.store.sprites.report import write_report
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.places import key_of


def sheet(columns: int, rows: int, frames: int, cell: tuple[int, int] = (10, 12)) -> Image.Image:
    """A sheet with the first `frames` cells drawn in and the rest transparent.

    Each frame is a filled rectangle inset by two pixels, so the frames have a
    bounding box smaller than the cell -- which is what the crop has to cope
    with and what a per-frame crop would make jitter.
    """
    width, height = cell[0] * columns, cell[1] * rows
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    for index in range(frames):
        row, column = divmod(index, columns)
        left, top = column * cell[0] + 2, row * cell[1] + 2
        for x in range(left, left + cell[0] - 4):
            for y in range(top, top + cell[1] - 4):
                image.putpixel((x, y), (200, 30, 30, 255))
    return image


class TestTheGrid:
    def test_a_full_grid_is_found(self) -> None:
        assert choose(sheet(4, 4, 16), 16) == Grid(4, 4)

    def test_padding_past_the_last_frame_is_what_refuses_a_wrong_grid(self) -> None:
        # 22 frames in a 5x5 grid leaves cells 22, 23 and 24 empty, which is
        # what a right answer looks like. A 25x1 grid divides the same sheet and
        # holds the same 22 frames -- but its cells 22..24 fall inside the drawn
        # area, so its "padding" is not empty and it is refused.
        #
        # This is the constraint that makes detection reliable rather than a
        # coin toss, and it only exists because the game ships the frame count.
        image = sheet(5, 5, 22)
        assert Grid(5, 5) in candidates(image, 22)
        assert Grid(25, 1) not in candidates(image, 22)
        assert choose(image, 22) == Grid(5, 5)

    def test_a_sheet_no_grid_fits_yields_nothing(self) -> None:
        # 21 named frames on a sheet that cannot hold them in any even grid.
        # Nothing is the right answer: half a monster in every frame looks like
        # a bug in the game rather than a bug here.
        assert choose(sheet(2, 2, 4), 21) is None
        assert candidates(sheet(2, 2, 4), 21) == []

    def test_the_monsters_own_height_only_breaks_a_tie(self) -> None:
        # `HeightOfMonster` gives the right frame height for 140 of 223 sheets
        # and fails quietly on the rest, so it sits below the pixel evidence.
        # Here it agrees with a grid the pixels had already settled on.
        image = sheet(4, 4, 16, cell=(10, 12))
        assert choose(image, 16, height_of_monster=12) == Grid(4, 4)
        # ...and a wrong height does not drag the answer away from the pixels.
        assert choose(image, 16, height_of_monster=999) == Grid(4, 4)


class TestTheOverrideFile:
    @staticmethod
    def _with(body: str, tmp_path: Path) -> Any:
        """Read `sprite_grids.toml` from a file written here instead."""
        overrides.forget_everything_read()
        folder = tmp_path / overrides.FOLDER_OF["sprite_grids"]
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "sprite_grids.toml").write_text(body, encoding="utf-8")
        original = overrides.loader.OVERRIDES_DIR
        overrides.loader.OVERRIDES_DIR = tmp_path
        return original

    @staticmethod
    def _restore(original: Any) -> None:
        overrides.loader.OVERRIDES_DIR = original
        overrides.forget_everything_read()

    def test_the_shipped_file_parses(self) -> None:
        # A file that fails to parse would only be noticed by whoever next
        # writes an entry into it, which is the worst time to find out.
        overrides.sprite_grids.cache_clear()
        overrides.sprite_grids()
        overrides.sprite_grids.cache_clear()

    def test_a_stub_is_not_an_answer(self, tmp_path: Path) -> None:
        # 0 x 0 is how the file says "nobody has looked at this one yet". It has
        # to load, and it has to have no effect at all until it is filled in.
        original = self._with(
            '[[grid]]\nmonster = "w7a3"\ncolumns = 0\nrows = 0\n', tmp_path
        )
        try:
            assert overrides.sprite_grids() == {}
            assert overrides.unfilled_grids() == ("w7a3",)
        finally:
            self._restore(original)

    def test_a_half_filled_stub_is_refused(self, tmp_path: Path) -> None:
        # Five columns and no rows is somebody interrupted, and the grid it
        # would produce is not one they chose.
        original = self._with(
            '[[grid]]\nmonster = "w7a3"\ncolumns = 0\nrows = 6\n', tmp_path
        )
        try:
            with pytest.raises(ValueError, match="neither a grid nor"):
                overrides.sprite_grids()
        finally:
            self._restore(original)

    def test_one_monster_may_have_a_grid_for_each_of_its_sheets(
        self, tmp_path: Path
    ) -> None:
        # `ghost` ships two sheets on 1.20a. Keyed on the monster alone, the
        # second entry would read as a duplicate of the first.
        original = self._with(
            '[[grid]]\nmonster = "ghost"\nsheet = "sprite-2-63"\n'
            "columns = 5\nrows = 5\n\n"
            '[[grid]]\nmonster = "ghost"\nsheet = "sprite-2-132"\n'
            "columns = 5\nrows = 4\n",
            tmp_path,
        )
        try:
            assert overrides.sprite_grids() == {
                ("ghost", "sprite-2-63"): (5, 5),
                ("ghost", "sprite-2-132"): (5, 4),
            }
        finally:
            self._restore(original)

    def test_two_entries_for_one_sheet_are_refused(self, tmp_path: Path) -> None:
        original = self._with(
            '[[grid]]\nmonster = "ghost"\nsheet = "sprite-2-63"\n'
            "columns = 5\nrows = 5\n\n"
            '[[grid]]\nmonster = "ghost"\nsheet = "sprite-2-63"\n'
            "columns = 4\nrows = 4\n",
            tmp_path,
        )
        try:
            with pytest.raises(ValueError, match="Two sprite grids"):
                overrides.sprite_grids()
        finally:
            self._restore(original)


class TestSplittingTheStrip:
    """The idle ends at `movingFrame`, the walk at `deathFrame - 1`.

    The game's own actor code wraps the idle to 0 once the frame reaches
    `_MovingFrame`, jumps a moving actor back to `_MovingFrame` whenever it is
    below that *or above `_DeathFrame - 2`*, and puts a dying one on
    `_DeathFrame`. So the frame at `deathFrame - 1` is shown in none of the
    three, and on 170 of the 219 sheets it is a pixel copy of the frame at
    `movingFrame` -- the strip closing its own walk loop.
    """

    def test_the_games_markers_divide_the_strip(self) -> None:
        frames = [Image.new("RGBA", (4, 4)) for _ in range(16)]
        parts = animate.split(frames, moving_frame=4, death_frame=12)
        assert [len(part) for part in parts.values()] == [4, 7, 4]
        assert set(parts) == {animate.IDLE, animate.WALKING, animate.DEATH}

    def test_the_moving_frame_is_the_first_of_the_walk(self) -> None:
        # The frame at `movingFrame` starts the walk. Off by one here is off by
        # one on every monster, and it has been wrong in both directions.
        frames = [Image.new("RGBA", (1, 1), (index, 0, 0, 255)) for index in range(10)]
        parts = animate.split(frames, moving_frame=3, death_frame=7)
        assert parts[animate.IDLE][-1] is frames[2]
        assert parts[animate.WALKING][0] is frames[3]

    def test_the_death_frame_is_the_first_of_the_death(self) -> None:
        frames = [Image.new("RGBA", (1, 1), (index, 0, 0, 255)) for index in range(10)]
        parts = animate.split(frames, moving_frame=3, death_frame=7)
        assert parts[animate.DEATH][0] is frames[7]

    def test_the_walk_stops_one_frame_short_of_the_death(self) -> None:
        # `getCurrentFrame() > _DeathFrame - 2` sends a walking monster back to
        # `_MovingFrame`, so frame 6 is never shown while walking. It is also a
        # copy of frame 3 on most sheets, and playing it put the same pose on
        # screen twice at the seam of every walk loop.
        frames = [Image.new("RGBA", (1, 1), (index, 0, 0, 255)) for index in range(10)]
        parts = animate.split(frames, moving_frame=3, death_frame=7)
        assert parts[animate.WALKING][-1] is frames[5]

    def test_the_frame_before_the_death_belongs_to_nothing(self) -> None:
        # One frame of the strip is shown in none of the three, and it is the
        # only one. Asserted as a count so that a boundary moving on one side
        # without the other is a failure rather than a silent re-slice.
        frames = [Image.new("RGBA", (1, 1), (index, 0, 0, 255)) for index in range(10)]
        parts = animate.split(frames, moving_frame=3, death_frame=7)
        assert sum(len(part) for part in parts.values()) == len(frames) - 1
        assert not any(frames[6] in part for part in parts.values())

    def test_a_monster_that_never_stands_still_has_no_idle(self) -> None:
        # `movingFrame` is 0 for 43 of the sheets, and the game's own guard
        # (`0 != _MovingFrame`) never runs the idle loop for them. An empty
        # stretch is absent, so no one-frame `Idle` GIF is written.
        frames = [Image.new("RGBA", (4, 4)) for _ in range(12)]
        parts = animate.split(frames, moving_frame=0, death_frame=8)
        assert animate.IDLE not in parts
        assert len(parts[animate.WALKING]) == 7
        assert len(parts[animate.DEATH]) == 4

    def test_a_marker_past_the_end_clamps_rather_than_raising(self) -> None:
        # The resource table and MonsterDefinitions are two different files, so
        # a patch can move one before the other. Clamping loses the tail of an
        # animation; raising would lose the monster.
        frames = [Image.new("RGBA", (4, 4)) for _ in range(6)]
        parts = animate.split(frames, moving_frame=2, death_frame=99)
        assert len(parts[animate.IDLE]) == 2
        assert len(parts[animate.WALKING]) == 4
        assert animate.DEATH not in parts


class TestTheDeathDissolve:
    """A GIF has one bit of transparency, so a fade has to take pixels away."""

    solid = Image.new("RGBA", (40, 40), (200, 30, 30, 255))

    def _opaque(self, frame: Image.Image) -> int:
        return sum(1 for value in frame.getchannel("A").tobytes() if value)

    def test_each_step_takes_more_pixels_than_the_one_before(self) -> None:
        # The version this replaces lowered the alpha instead, which a GIF
        # discards: six frames identical to the one before them, then a hard
        # cut. Measured on Rat Death.gif -- 693 opaque pixels in every one.
        counts = [self._opaque(frame) for frame in animate._fade(self.solid)]
        assert counts == sorted(counts, reverse=True)
        assert len(set(counts)) == len(counts)

    def test_it_is_six_dissolve_steps_and_then_a_blank(self) -> None:
        # The tool this replaces composites six masks and appends a blank. This
        # wrote six frames whose sixth was the blank, so it had five steps and
        # a comment saying it had six.
        counts = [self._opaque(frame) for frame in animate._fade(self.solid)]
        assert len(counts) == animate.FADE_FRAMES == 7
        assert all(count for count in counts[:-1])

    def test_it_ends_with_nothing(self) -> None:
        assert self._opaque(animate._fade(self.solid)[-1]) == 0

    def test_no_pixel_is_left_half_transparent(self) -> None:
        # Partial alpha does not survive the writer, so a step that produced any
        # would be a step that changed nothing.
        for frame in animate._fade(self.solid):
            assert set(frame.getchannel("A").tobytes()) <= {0, 255}

    def test_what_goes_is_spread_rather_than_clumped(self) -> None:
        # An ordered dither takes a pixel from every four-by-four block, so the
        # sprite thins out evenly instead of being eaten from one corner.
        half = animate._fade(self.solid)[2].getchannel("A").tobytes()
        rows = [
            sum(1 for value in half[y * 40 : (y + 1) * 40] if value)
            for y in range(0, 40, 4)
        ]
        assert max(rows) - min(rows) <= 10

    def test_it_is_the_same_every_run(self) -> None:
        first = [frame.tobytes() for frame in animate._fade(self.solid)]
        assert first == [frame.tobytes() for frame in animate._fade(self.solid)]

    def test_a_transparent_pixel_is_not_brought_back(self) -> None:
        part = Image.new("RGBA", (8, 8), (0, 0, 0, 0))
        part.putpixel((4, 4), (255, 255, 255, 255))
        assert self._opaque(animate._fade(part)[0]) <= 1


class TestWritingTheGifs:
    def test_every_frame_of_one_animation_shares_a_crop_box(self) -> None:
        # A per-frame crop makes the monster jump around inside the GIF,
        # because the tight bounding box moves with the animation.
        wide = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
        for x in range(2, 18):
            wide.putpixel((x, 10), (255, 0, 0, 255))
        narrow = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
        narrow.putpixel((10, 10), (255, 0, 0, 255))
        cropped = animate.framed([wide, narrow])
        assert cropped[0].size == cropped[1].size

    def test_three_gifs_are_written_and_they_open(self, tmp_path: Path) -> None:
        image = sheet(4, 4, 16)
        frames = animate.cut(image, Grid(4, 4), 16)
        parts = animate.split(frames, moving_frame=4, death_frame=12)
        written = animate.write(parts, tmp_path, "Green Mushroom")
        assert len(written.written) == 3
        for target in written.written:
            with Image.open(target) as opened:
                assert opened.format == "GIF"
                assert opened.n_frames > 1  # type: ignore[attr-defined]

    def test_a_transparent_frame_stays_transparent(self, tmp_path: Path) -> None:
        # Pillow writes black where transparency was unless the palette is
        # remapped -- python-pillow/Pillow#4640 -- which is the whole reason
        # `transparent_gif` is vendored. Every monster would be on a black
        # rectangle without it.
        image = sheet(2, 2, 4)
        parts = animate.split(animate.cut(image, Grid(2, 2), 4), 0, 2)
        written = animate.write(parts, tmp_path, "Test")
        with Image.open(written.written[0]) as opened:
            assert opened.info.get("transparency") == 0

    def test_the_same_frames_encode_to_the_same_bytes_twice(
        self, tmp_path: Path
    ) -> None:
        # The defect this pins: the transparency colour was invented with an
        # unseeded `randrange`, and `_adjust_palette` fills every unused slot of
        # the 256-entry table with it. Two runs of identical code over identical
        # frames gave 590 GIFs of which 0 matched -- so an export could not be
        # compared with itself, let alone across builds, and our own noise was
        # indistinguishable from the game redrawing a monster.
        image = sheet(2, 2, 4)
        parts = animate.split(animate.cut(image, Grid(2, 2), 4), 0, 2)
        first = animate.write(parts, tmp_path / "one", "Test")
        second = animate.write(parts, tmp_path / "two", "Test")

        assert [p.name for p in first.written] == [p.name for p in second.written]
        for one, two in zip(first.written, second.written, strict=True):
            assert one.read_bytes() == two.read_bytes(), one.name

    def test_two_identical_frames_are_both_written(self, tmp_path: Path) -> None:
        # Pillow drops a frame whose bytes match its predecessor and does not
        # give its duration to the frame it kept, so an animation of repeated
        # stills gets shorter rather than staying still. A transparency colour
        # that depends only on the palette makes two identical frames identical
        # and triggers exactly that -- measured at 16 of 590 animations, one
        # falling from 24 frames to 17. The colour therefore varies with the
        # frame's ordinal, and this is what would notice if it stopped.
        one_cell = sheet(1, 1, 1)
        frames = [one_cell.copy(), one_cell.copy(), one_cell.copy()]
        target = tmp_path / "Still.gif"
        transparent_gif.save_transparent_gif(frames, 120, target)

        with Image.open(target) as opened:
            assert opened.n_frames == 3  # type: ignore[attr-defined]

    def test_the_death_animation_fades_out(self, tmp_path: Path) -> None:
        # Without the fade a death GIF ends on the corpse and loops straight
        # back to it, which reads as a stutter rather than as dying.
        image = sheet(2, 2, 4)
        parts = animate.split(animate.cut(image, Grid(2, 2), 4), 0, 2)
        written = animate.write(parts, tmp_path, "Test")
        death = next(p for p in written.written if p.name.endswith("Death.gif"))
        with Image.open(death) as opened:
            assert opened.n_frames == 2 + animate.FADE_FRAMES  # type: ignore[attr-defined]


class TestTheScale:
    """Two output pixels to one of the game's, and nothing between them."""

    def test_every_block_of_every_written_frame_is_one_colour(
        self, tmp_path: Path
    ) -> None:
        # This is what says the filter was nearest. Any interpolating one puts a
        # colour between two pixels, and on art drawn a pixel at a time that is a
        # blur -- which nothing else here would notice, because the size would
        # still be right and the picture would still open.
        image = sheet(4, 4, 16)
        parts = animate.split(animate.cut(image, Grid(4, 4), 16), 4, 12)
        for target in animate.write(parts, tmp_path, "Blocky").written:
            with Image.open(target) as opened:
                for index in range(opened.n_frames):  # type: ignore[attr-defined]
                    opened.seek(index)
                    assert _blocks_are_solid(opened.convert("RGBA")), (
                        f"{target.name} frame {index}"
                    )

    def test_a_frame_is_exactly_twice_what_it_was(self) -> None:
        one = Image.new("RGBA", (7, 11), (0, 0, 0, 0))
        assert animate.upscaled([one])[0].size == (14, 22)

    def test_the_fade_is_scaled_with_the_frame_rather_than_over_it(
        self, tmp_path: Path
    ) -> None:
        # The order is the decision. Scaling before the fade leaves the dither
        # grid four output pixels across; scaling after leaves it eight, and
        # eight is the one wanted -- a dissolve finer than the sprite's own
        # pixels reads as noise rather than as fading.
        image = sheet(2, 2, 4)
        parts = animate.split(animate.cut(image, Grid(2, 2), 4), 0, 2)
        written = animate.write(parts, tmp_path, "Fader")
        death = next(p for p in written.written if p.name.endswith("Death.gif"))
        with Image.open(death) as opened:
            opened.seek(opened.n_frames - 2)  # type: ignore[attr-defined]
            assert _blocks_are_solid(opened.convert("RGBA"))

    def test_the_scale_does_not_cost_a_frame(self, tmp_path: Path) -> None:
        # Pillow drops a frame whose bytes match its predecessor without giving
        # its duration to the frame it kept, and scaling changes every frame's
        # bytes. So the guard that stops that -- a transparency colour varying
        # with the frame's ordinal -- is re-checked here rather than assumed.
        one_cell = sheet(1, 1, 1)
        frames = animate.upscaled([one_cell.copy() for _ in range(3)])
        target = tmp_path / "Still.gif"
        transparent_gif.save_transparent_gif(frames, 120, target)
        with Image.open(target) as opened:
            assert opened.n_frames == 3  # type: ignore[attr-defined]


def _blocks_are_solid(frame: Image.Image) -> bool:
    """Whether every SCALE x SCALE block of this frame is one colour."""
    width, height = frame.size
    if width % animate.SCALE or height % animate.SCALE:
        return False
    pixels = frame.load()
    assert pixels is not None
    step = animate.SCALE
    for top in range(0, height, step):
        for left in range(0, width, step):
            corner = pixels[left, top]
            for y in range(top, top + step):
                for x in range(left, left + step):
                    if pixels[x, y] != corner:
                        return False
    return True


def test_a_gif_written_from_a_real_sheet_is_smaller_than_the_sheet(
    tmp_path: Path,
) -> None:
    # The crop is the point: a 200x200 sheet of 16 frames should give a GIF the
    # size of one frame, not of the sheet.
    image = sheet(4, 4, 16, cell=(50, 50))
    frames = animate.cut(image, Grid(4, 4), 16)
    parts = animate.split(frames, 4, 12)
    written = animate.write(parts, tmp_path, "Big")
    with Image.open(written.written[0]) as opened:
        assert opened.size[0] < image.size[0]
        assert opened.size[1] < image.size[1]


def test_a_sheet_read_from_bytes_round_trips() -> None:
    # The export reads pictures out of a pak as bytes, not off disk.
    buffer = io.BytesIO()
    sheet(3, 2, 6).save(buffer, format="PNG")
    reopened = Image.open(io.BytesIO(buffer.getvalue())).convert("RGBA")
    assert choose(reopened, 6) == Grid(3, 2)


class TestTheAudit:
    def test_a_clean_cut_is_called_clean(self) -> None:
        # Frames inset inside their cells, all the same size, none empty: the
        # shape every one of the twenty known-correct cuts has.
        image = sheet(4, 4, 16)
        found = audit(image, Grid(4, 4), 16)
        assert found.verdict is Verdict.Clean
        assert found.reasons == ()
        assert found.distance == 0

    def test_art_running_off_the_sides_is_caught(self) -> None:
        # What a grid one column out looks like: every frame's art cut at the
        # cell wall. This is the measure that catches a wrong grid, and it is
        # why the bottom edge is excluded -- a monster stands on its cell floor.
        image = Image.new("RGBA", (40, 40), (200, 0, 0, 255))
        found = audit(image, Grid(4, 4), 16)
        assert found.verdict is Verdict.Suspect
        assert any("runs off" in reason for reason in found.reasons)

    def test_a_frame_shaped_like_a_sliver_is_caught(self) -> None:
        # A 5-pixel-wide cell is not a monster. Grids like this were being
        # chosen before the shape of a frame was part of the evidence.
        image = sheet(20, 1, 20, cell=(5, 60))
        found = audit(image, Grid(20, 1), 20)
        assert found.verdict is Verdict.Suspect
        assert any("as wide as it is tall" in reason for reason in found.reasons)

    def test_an_empty_frame_is_caught(self) -> None:
        # The game says the animation has this many frames. One of them being
        # blank means the grid is putting the art somewhere else.
        image = sheet(4, 4, 12)
        found = audit(image, Grid(4, 4), 16)
        assert found.verdict is Verdict.Suspect
        assert any("empty" in reason for reason in found.reasons)

    def test_the_bottom_edge_alone_is_not_suspicious(self) -> None:
        # Every monster stands on the floor of its cell. Counting the bottom
        # would call all twenty known-correct cuts suspect.
        image = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
        for index in range(16):
            row, column = divmod(index, 4)
            for x in range(column * 10 + 2, column * 10 + 8):
                for y in range(row * 10 + 3, row * 10 + 10):
                    image.putpixel((x, y), (200, 0, 0, 255))
        assert audit(image, Grid(4, 4), 16).verdict is Verdict.Clean

    def test_the_chosen_grid_is_the_one_that_audits_best(self) -> None:
        # Selection and checking share one envelope on purpose. Two sets of
        # thresholds would drift apart, and the pair that disagreed would be
        # the one nobody noticed.
        image = sheet(5, 5, 22)
        chosen = choose(image, 22)
        assert chosen is not None
        best = min(candidates(image, 22), key=lambda g: audit(image, g, 22).distance)
        assert chosen == best


class TestWhereASheetGoes:
    """One rule, because the image export files the sheet and the sprite export
    files the GIFs cut out of it, and they must not disagree."""

    def test_a_named_group_beats_the_world_and_the_companion_table(self) -> None:
        # Every Rift monster is in `CompanionRepo`, which is true and unhelpful:
        # the Rift is where you meet them.
        assert sprite_folder("rift1", "", companion=True) == "Rift"
        assert sprite_folder("mini3a", "") == "Miniboss"

    def test_the_world_beats_the_companion_table(self) -> None:
        # 94 of 219 sheets are both, and the world wins: a Blunder Hills
        # monster belongs under Blunder Hills even though you can also own
        # one.
        assert sprite_folder("mushG", "Blunder Hills", companion=True) == "Blunder Hills"

    def test_a_companion_with_no_world_is_a_companion(self) -> None:
        # The 68 that are only companions -- Squirrel, Mr Pig, Glunko Supreme.
        assert sprite_folder("Pet0", "", companion=True) == "Companion"

    def test_everything_else_says_so_rather_than_being_grouped(self) -> None:
        # 30 sheets: healing runes, ore nodes, event drops. Naming a folder for
        # them out of the shape of their ids would be a folder nobody can look
        # up.
        assert sprite_folder("rockG", "") == "_other"

    def test_a_key_that_merely_starts_the_same_is_not_swept_up(self) -> None:
        # The override file uses exact keys for this reason: `Pet*` reads as
        # "the pets" and would take a monster called `Petal` the day one is
        # added. A monster missing its folder is visible; one wrongly filed is
        # not.
        assert sprite_folder("miniature", "") == "_other"
        assert sprite_folder("rift1extra", "") == "_other"


def test_a_sprite_sheets_category_is_keyed_by_its_path(tmp_path: Path) -> None:
    """The bug this pins failed silently and cost 219 sheets their folder.

    `key` is the loop variable holding the asset's path, and the sprite branch
    reassigned it to the monster's registration key -- so every category was
    filed under `mushG` rather than under a picture, and the sheets quietly
    stopped being categorised while everything still ran.
    """
    directory = tmp_path / "capture"
    directory.mkdir(parents=True)
    (directory / Artefact.DATA.filename).write_text(
        json.dumps(
            {
                key_of("AssetRepo"): {
                    "assets/graphics/1x/sprite-2-0.png": {
                        "name": "sprite-2-0",
                        "displayName": "Green Mushroom",
                        "namedBy": "Sprite",
                    }
                },
                key_of("MonsterRepo"): {"mushG": {"name": "Green Mushroom"}},
                key_of("MonsterMapRepo"): {
                    "mushG": {"displayName": "Green Mushroom", "world": "Blunder Hills"}
                },
                key_of("CompanionRepo"): {"mushG": {}},
            }
        ),
        encoding="utf-8",
    )
    entry = VersionEntry(
        sha256="b" * 64,
        captured="2026-08-26 00:00:00",
        directory="c",
        label="1.20a",
    )
    categories = ArchivedVersion(entry=entry, directory=directory).asset_categories()
    assert list(categories) == ["assets/graphics/1x/sprite-2-0.png"]
    assert categories["assets/graphics/1x/sprite-2-0.png"] == Category(
        "Enemies", "Sprites/Blunder Hills"
    )


class TestTheReportNamesMonsters:
    """`sprite-2-183.png` says nothing about which monster needs looking at."""

    def _result(self) -> SpriteExport:
        result = SpriteExport(root=Path("images"))
        result.named = {"assets/graphics/1x/sprite-2-183.png": "Axolotl"}
        result.keys = {"assets/graphics/1x/sprite-2-183.png": "Pet12"}
        result.unresolved = {
            "assets/graphics/1x/sprite-2-183.png": "no grid divides 666x540 into 21"
        }
        return result

    def test_an_unresolved_sheet_is_listed_under_its_display_name(
        self, tmp_path: Path
    ) -> None:
        target = write_report("1.20a", self._result(), tmp_path / "grids.md")
        page = target.read_text(encoding="utf-8")
        assert "| Axolotl |" in page

    def test_it_also_carries_the_key_an_override_is_written_against(
        self, tmp_path: Path
    ) -> None:
        # The override file keys on the registration key, not the display name:
        # a key survives the renames a display name goes through. Both are in
        # the table because they answer different questions.
        page = write_report("1.20a", self._result(), tmp_path / "grids.md").read_text(
            encoding="utf-8"
        )
        assert "`Pet12`" in page
        assert "`sprite-2-183.png`" in page

    def test_the_printed_summary_names_them_too(self) -> None:
        assert "Axolotl:" in self._result().render()
        assert "sprite-2-183.png:" not in self._result().render()

    def test_a_sheet_that_failed_before_it_was_named_still_reads(
        self, tmp_path: Path
    ) -> None:
        # A picture that will not open fails before anything is recorded about
        # it, and a row of empty cells reads as a monster with no name rather
        # than as one that could not be read.
        result = SpriteExport(root=Path("images"))
        result.unresolved = {"assets/data/broken.png": "FileNotFoundError"}
        page = write_report("1.20a", result, tmp_path / "grids.md").read_text(
            encoding="utf-8"
        )
        assert "`broken.png`" in page
        assert "FileNotFoundError" in page


class TestTheSheetsThatAreNotNamed:
    """A sheet nobody can name is a different kind of missing from one nobody
    has counted, and the report has to keep them apart. An override fixes the
    second and can do nothing about the first."""

    def _result(self, shipped: int) -> SpriteExport:
        result = SpriteExport(root=Path("images"))
        result.named = {"assets/graphics/1x/sprite-2-0.png": "Green Mushroom"}
        result.shipped = shipped
        return result

    def test_they_are_counted_against_what_the_sprite_ships(
        self, tmp_path: Path
    ) -> None:
        page = write_report("1.20a", self._result(238), tmp_path / "grids.md").read_text(
            encoding="utf-8"
        )
        assert "**237 of 238.**" in page

    def test_the_section_says_a_grid_is_not_what_is_missing(
        self, tmp_path: Path
    ) -> None:
        # Counting a grid for one of these is wasted work: what is missing is
        # the monster, and the section has to say so or the reader spends an
        # evening on the wrong worklist. It used to send them to
        # `sprite_sheets.toml` because the pairing was somebody's to work out;
        # the game states it, so there is no worklist to send them to and the
        # section says what these sheets are instead.
        page = write_report("1.20a", self._result(238), tmp_path / "grids.md").read_text(
            encoding="utf-8"
        )
        assert "no entry in `overrides/sprites/sprite_grids.toml` will help" in page
        assert "ties to no monster this export holds" in page

    def test_nothing_is_said_when_every_sheet_is_named(self, tmp_path: Path) -> None:
        # The section is not a permanent fixture: once the records are read
        # properly there is nothing to report, and a heading over a zero reads
        # as a problem.
        page = write_report("1.20a", self._result(1), tmp_path / "grids.md").read_text(
            encoding="utf-8"
        )
        assert "Sheets that are not here" not in page


class TestTheSheetsBoundByHand:
    """`overrides/sprites/sprite_sheets.toml`: which picture a monster is drawn on.

    The game states it -- an animation carries the id that is the number in its
    filename -- so the file is empty and the route survives only for a build
    that broke that rule. Its two refusals are what make it worth keeping: one
    picture under two names is the shape of the bug it was written to undo.
    """

    def test_the_shipped_file_holds_nothing_to_work_out_by_hand(self) -> None:
        # It held 60 entries while the pairing was derived by counting. The
        # declared ids reproduce 57 of them and contradict 3, all three being
        # entries whose own note says the picture could not be measured -- so
        # keeping any of them would put a wrong answer back on top of a right
        # one, because an entry always wins.
        overrides.sprite_sheets.cache_clear()
        assert overrides.sprite_sheets() == {}

    def test_two_monsters_may_not_claim_one_sheet(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # One picture under two names is the exact shape of the bug this file
        # was written to undo, so it is refused when the file is read rather
        # than found later in a wrong animation.
        monkeypatch.setattr(
            overrides.sprites,
            "load",
            lambda _name: {
                "sheet": [
                    {"monster": "r0b", "sheet": "sprite-2-246"},
                    {"monster": "r0a", "sheet": "sprite-2-246"},
                ]
            },
        )
        overrides.sprite_sheets.cache_clear()
        with pytest.raises(ValueError, match="both claim"):
            overrides.sprite_sheets()
        overrides.sprite_sheets.cache_clear()

    def test_one_monster_may_not_have_two_sheets(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            overrides.sprites,
            "load",
            lambda _name: {
                "sheet": [
                    {"monster": "r0b", "sheet": "sprite-2-246"},
                    {"monster": "r0b", "sheet": "sprite-2-239"},
                ]
            },
        )
        overrides.sprite_sheets.cache_clear()
        with pytest.raises(ValueError, match="Two sheets for"):
            overrides.sprite_sheets()
        overrides.sprite_sheets.cache_clear()

    def test_an_entry_is_refused_without_its_fields(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(
            overrides.sprites, "load", lambda _name: {"sheet": [{"monster": "r0b"}]}
        )
        overrides.sprite_sheets.cache_clear()
        with pytest.raises(ValueError, match="no 'sheet' field"):
            overrides.sprite_sheets()
        overrides.sprite_sheets.cache_clear()

    def test_every_bound_sheet_is_one_the_game_ships(self) -> None:
        # A binding that names no real file is invisible: it would simply never
        # fire, and the monster would stay unnamed for a reason nobody could see.
        overrides.sprite_sheets.cache_clear()
        for sheet in overrides.sprite_sheets().values():
            assert sheet.startswith("sprite-")
            assert sheet.rsplit("-", 1)[-1].isdigit()


class TestWhenEveryCutHasBeenVouchedFor:
    """The suspect list stops being a worklist once the entries are written.

    The same sheets stay listed either way -- the audit goes on measuring a
    hand-written grid even though it no longer overrules one, which is how a
    stale entry stays visible -- so only the words can say which it is.
    """

    def _result(self, withheld: int) -> SpriteExport:
        result = SpriteExport(root=Path("images"))
        path = "assets/graphics/1x/sprite-2-26.png"
        result.named = {path: "Rat"}
        result.keys = {path: "ratB"}
        result.frames = {path: 25}
        result.sizes = {path: (350, 66)}
        result.grids = {path: (5, 5, "overridden")}
        result.audits = {path: audit(sheet(5, 5, 25), Grid(5, 5), 25)}
        result.withheld = withheld
        return result

    def test_a_page_of_written_animations_does_not_say_they_are_withheld(
        self, tmp_path: Path
    ) -> None:
        page = write_report(
            "1.20a", self._result(withheld=0), tmp_path / "grids.md"
        ).read_text(encoding="utf-8")
        assert "**All of these are written.**" in page
        assert "are not written" not in page

    def test_it_says_why_they_are_still_listed(self, tmp_path: Path) -> None:
        # Otherwise a vouched-for sheet on a list headed "does not look right"
        # reads as an unfixed problem.
        page = write_report(
            "1.20a", self._result(withheld=0), tmp_path / "grids.md"
        ).read_text(encoding="utf-8")
        assert "An entry that has gone stale" in page

    def test_the_worklist_wording_comes_back_when_something_is_withheld(
        self, tmp_path: Path
    ) -> None:
        page = write_report(
            "1.20a", self._result(withheld=3), tmp_path / "grids.md"
        ).read_text(encoding="utf-8")
        assert "**3 of these are not written.**" in page
        assert "grid_check" in page

    def test_the_printed_summary_stops_warning_about_it_too(self) -> None:
        assert "not written" not in self._result(withheld=0).render()
        assert "not written" in self._result(withheld=3).render()


class TestASheetIsCutByItsOwnMonster:
    """`Potluck` is `luckEvent2` (4, 13) and `PotG` (11, 22): two monsters, one name."""

    PATH = "assets/graphics/1x/sprite-2-232.png"

    def _capture(self, tmp_path: Path, monster: str | None) -> ArchivedVersion:
        row: dict[str, Any] = {
            "name": "sprite-2-232",
            "displayName": "Potluck",
            "namedBy": "Sprite",
            "frames": 25,
        }
        if monster is not None:
            row["monster"] = monster
        directory = tmp_path / "capture"
        directory.mkdir()
        (directory / Artefact.DATA.filename).write_text(
            json.dumps(
                {
                    key_of("AssetRepo"): {self.PATH: row},
                    key_of("MonsterRepo"): {
                        "luckEvent2": {
                            "name": "Potluck",
                            "movingFrame": 4,
                            "deathFrame": 13,
                        },
                        "PotG": {"name": "Potluck", "movingFrame": 11, "deathFrame": 22},
                    },
                }
            ),
            encoding="utf-8",
        )
        entry = VersionEntry(
            sha256="c" * 64, captured="2026-10-07 00:00:00", directory="c", label="1.22"
        )
        return ArchivedVersion(entry=entry, directory=directory)

    def test_the_sheets_own_key_decides(self, tmp_path: Path) -> None:
        found, refused = find_sheets(self._capture(tmp_path, "PotG"))
        assert [(s.monster, s.moving_frame, s.death_frame) for s in found] == [
            ("PotG", 11, 22)
        ]
        assert refused == {}

    def test_a_shared_name_with_no_key_is_refused_not_guessed(
        self, tmp_path: Path
    ) -> None:
        found, refused = find_sheets(self._capture(tmp_path, None))
        assert found == []
        assert "shared by 2 monsters" in refused[self.PATH]

    def test_a_name_only_one_monster_has_still_cuts_without_a_key(
        self, tmp_path: Path
    ) -> None:
        capture = self._capture(tmp_path, None)
        path = capture.directory / Artefact.DATA.filename
        data = json.loads(path.read_text(encoding="utf-8"))
        del data[key_of("MonsterRepo")]["luckEvent2"]
        path.write_text(json.dumps(data), encoding="utf-8")
        found, refused = find_sheets(capture)
        assert [s.monster for s in found] == ["PotG"]
        assert refused == {}
