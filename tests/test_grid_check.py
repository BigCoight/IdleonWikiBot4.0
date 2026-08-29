"""Typing a sprite sheet's grid over a picture of it.

The window itself is not tested -- what is tested is everything that decides
what gets written down, because this tool's whole job is to put a number a
person read off a picture into the one entry that describes that picture.
"""

from __future__ import annotations

import pytest
from PIL import Image

from idleonwikibot.core.tools.assets import grid_check

STUBS = '''# Rat -- 350x66, 25 frames
#   the detector chose 5 x 5
[[grid]]
monster = "ratB"
sheet = "sprite-2-26"
columns = 0
rows = 0
note = ""

# Ghost -- 300x240, 19 frames
[[grid]]
monster = "ghost"
sheet = "sprite-2-132"
columns = 5
rows = 4
note = "counted"

# Frog -- 200x160, 20 frames
[[grid]]
monster = "frogG"
sheet = "sprite-2-23"
columns = 0
rows = 0
note = ""
'''


class TestWhatIsStillWaiting:
    def test_only_the_unfilled_ones_are_offered(self) -> None:
        assert grid_check.blank_stubs(STUBS) == ["sprite-2-26", "sprite-2-23"]

    def test_the_file_order_is_kept(self) -> None:
        # The file is worst-first, so working down it is working down the doubt.
        # A mapping would lose that, which is why this reads the text.
        assert grid_check.blank_stubs(STUBS)[0] == "sprite-2-26"

    def test_the_shipped_file_names_a_sheet_on_every_entry(self) -> None:
        # Without a stem the tool cannot find the entry again, and a monster
        # with two sheets cannot have one for each. Asserted over every entry
        # rather than over the blank ones: once they are all filled in there
        # are no blanks left, and a test that then checks nothing is worse
        # than no test.
        text = grid_check.GRIDS.read_text(encoding="utf-8")
        blocks = text.split("[[grid]]")[1:]
        assert blocks
        assert all('sheet = "sprite-' in block for block in blocks)

    def test_a_file_with_nothing_left_to_do_offers_nothing(self) -> None:
        filled = (
            '[[grid]]\nmonster = "ratB"\nsheet = "sprite-2-26"\n'
            "columns = 5\nrows = 5\n"
        )
        assert grid_check.blank_stubs(filled) == []


class TestWritingTheAnswerDown:
    def test_the_numbers_land_in_the_right_entry(self) -> None:
        out = grid_check.fill_in(STUBS, "sprite-2-23", 5, 4, "counted")
        block = out.split("[[grid]]")[3]
        assert 'monster = "frogG"' in block
        assert "columns = 5" in block and "rows = 4" in block

    def test_the_other_entries_are_untouched(self) -> None:
        out = grid_check.fill_in(STUBS, "sprite-2-23", 5, 4, "counted")
        assert out.split("[[grid]]")[1] == STUBS.split("[[grid]]")[1]

    def test_the_comments_above_it_survive(self) -> None:
        # They carry what the detector thought and why it was unsure, which is
        # the context for anybody re-reading the decision later. A
        # parse-and-rewrite would drop all of it.
        out = grid_check.fill_in(STUBS, "sprite-2-26", 5, 5, "counted")
        assert "#   the detector chose 5 x 5" in out

    def test_the_note_is_replaced_rather_than_appended(self) -> None:
        out = grid_check.fill_in(STUBS, "sprite-2-26", 5, 5, "looked at it")
        assert 'note = "looked at it"' in out
        assert out.count("note =") == STUBS.count("note =")

    def test_a_sheet_with_no_entry_is_refused(self) -> None:
        # Appending a second entry would leave the file with two answers for one
        # picture, which is the thing the loader refuses to load.
        with pytest.raises(KeyError, match="sprite-2-999"):
            grid_check.fill_in(STUBS, "sprite-2-999", 5, 5, "counted")


class TestAGridThatCannotBeUsed:
    picture = Image.new("RGBA", (350, 66))

    def test_one_that_divides_and_holds_the_frames_is_allowed(self) -> None:
        # Five columns of 70 and six rows of 11, holding all twenty-five.
        assert grid_check.divides(self.picture, 25, 5, 6) == ""

    def test_columns_that_do_not_divide_the_width(self) -> None:
        assert "do not divide 350" in grid_check.divides(self.picture, 25, 4, 3)

    def test_rows_that_do_not_divide_the_height(self) -> None:
        assert "do not divide 66" in grid_check.divides(self.picture, 25, 5, 5)

    def test_a_grid_too_small_for_the_frames(self) -> None:
        # 5x2 is ten cells and the animation has twenty-five. Taking it would
        # cut a monster in half rather than fail.
        assert "10 cells" in grid_check.divides(self.picture, 25, 5, 2)

    def test_nothing_typed_yet_is_not_an_error_worth_shouting_about(self) -> None:
        assert grid_check.divides(self.picture, 25, 0, 0)


class TestTheOverlay:
    def test_a_sheet_larger_than_the_window_is_scaled_down(self) -> None:
        shown = grid_check.overlay(Image.new("RGBA", (1800, 1400)), 4, 2, 2)
        assert shown.width <= grid_check.MAX_WIDTH
        assert shown.height <= grid_check.MAX_HEIGHT

    def test_a_small_sheet_is_left_alone(self) -> None:
        # Scaling a 95px sheet up would blur the very edges being counted.
        shown = grid_check.overlay(Image.new("RGBA", (95, 43)), 1, 1, 1)
        assert shown.size == (95, 43)

    def test_a_grid_that_does_not_divide_draws_no_lines(self) -> None:
        # Half a cell drawn over a sheet reads as a grid that nearly works.
        plain = Image.new("RGBA", (100, 100), (10, 10, 10, 255))
        assert grid_check.overlay(plain, 4, 3, 3).tobytes() == plain.tobytes()


class TestWhatWasTyped:
    @pytest.mark.parametrize(
        ("typed", "expected"),
        [
            ("6x5", (6, 5)),
            ("6 x 5", (6, 5)),
            ("6,5", (6, 5)),
            ("6 5", (6, 5)),
            (" 6X5 ", (6, 5)),
        ],
    )
    def test_the_forms_somebody_would_type(
        self, typed: str, expected: tuple[int, int]
    ) -> None:
        match = grid_check.TYPED.match(typed)
        assert match is not None
        assert (int(match.group(1)), int(match.group(2))) == expected

    @pytest.mark.parametrize("typed", ["", "6", "6x", "x5", "six by five", "6x5x4"])
    def test_what_is_not_an_answer_yet(self, typed: str) -> None:
        assert grid_check.TYPED.match(typed) is None
