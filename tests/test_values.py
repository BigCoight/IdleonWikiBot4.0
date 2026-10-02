"""Tests for naming a value the rule works out over and over.

The transform has to be worth nothing if it is not exactly right, so most of
these are statements about what it declines to touch: a value whose parts move
between its spellings, a run inside an operand, a line's leading keyword, and a
number that merely starts the same way.
"""

from __future__ import annotations

from idleonwikibot.core.logic.simplify import simplify


class TestARepeatedValueIsNamed:
    def test_a_value_spelled_three_times_is_named_once(self) -> None:
        text = (
            "cache.DNSM.A = save.Boats[0]\n"
            "if save.X == 0:\n"
            "    return if (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A) < 9"
            " then floor((5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A))"
            " else (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)"
        )
        assert simplify(text) == (
            "cache.DNSM.A = save.Boats[0]\n"
            "if save.X == 0:\n"
            "    A_value = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
            "    return if A_value < 9 then floor(A_value) else A_value"
        )

    def test_the_name_goes_under_the_write_it_reads(self) -> None:
        # `cache.DNSM.A` is set on the first line and read below it forever
        # after. A name above that line would stand for a value that does not
        # exist yet.
        text = (
            "cache.DNSM.A = save.Boats[0]\n"
            "save.P = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
            "save.Q = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
            "return (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)"
        )
        assert simplify(text).split("\n")[0] == "cache.DNSM.A = save.Boats[0]"
        assert simplify(text).split("\n")[1].startswith("A_value = ")

    def test_a_bracket_round_the_value_comes_away_with_it(self) -> None:
        text = (
            "save.P = 2 * ((1 + save.A / 100) * (1 + save.B / 100))\n"
            "save.Q = 3 * ((1 + save.A / 100) * (1 + save.B / 100))\n"
            "return ((1 + save.A / 100) * (1 + save.B / 100))"
        )
        assert "((" not in simplify(text).split("\n")[-1]

    def test_a_calls_own_brackets_are_not_taken_away(self) -> None:
        # `floor(A)` with `A` named must not come out as `floorA_value`.
        text = (
            "cache.DNSM.A = save.Boats[0]\n"
            "save.P = floor((5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A))\n"
            "save.Q = floor((5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A))\n"
            "return (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)"
        )
        assert "floorA_value" not in simplify(text)
        assert "floor(A_value)" in simplify(text)


class TestWhatItDeclinesToName:
    def test_a_value_reading_a_name_the_rule_assigns_is_left_alone(self) -> None:
        # `index` is a different number every time round, so the three
        # spellings are three values and a name for them would be one value
        # standing for many.
        text = (
            "for index in range(9):\n"
            "    save.P = (5 + 4 * save.A[index]) * pow(1.1, save.A[index])\n"
            "    save.Q = (5 + 4 * save.A[index]) * pow(1.1, save.A[index])\n"
            "    save.R = (5 + 4 * save.A[index]) * pow(1.1, save.A[index])"
        )
        assert "_value" not in simplify(text)

    def test_a_container_written_inside_a_loop_is_left_alone(self) -> None:
        text = (
            "for index in range(9):\n"
            "    cache.DNSM.A = index\n"
            "save.P = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
            "save.Q = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
            "return (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)"
        )
        assert "_value" not in simplify(text)

    def test_a_rule_that_is_one_returned_expression_is_left_alone(self) -> None:
        # A one-line rule is checked by `against_bare_values` against the
        # bundle's own expression. A definition line moves it to the statement
        # runner, which cannot run every rule -- so a tidier page would have
        # cost this one its strongest check.
        text = (
            "return if save.X == 0 then (5 + 4 * save.A[0]) * pow(1.1, save.A[0])"
            " else if save.X == 1 then 2 * (5 + 4 * save.A[0]) * pow(1.1, save.A[0])"
            " else 3 * (5 + 4 * save.A[0]) * pow(1.1, save.A[0])"
        )
        assert simplify(text) == text

    def test_a_number_that_merely_starts_the_same_is_not_replaced(self) -> None:
        # `Spelunk.AmberIndex` compares against 1000, 1000000000 and more. The
        # shorter comparison is the front of the longer one, and a plain
        # substring swap turns the longer into a number nobody wrote.
        text = (
            "if Spelunk('D', 0, 0) == 1000000000:\n"
            "    return 2\n"
            "elif Spelunk('D', 0, 0) == 1000:\n"
            "    return 1\n"
            "return 0"
        )
        assert simplify(text) == text

    def test_an_argument_list_is_not_a_value(self) -> None:
        # `(0, floor(x))` is two things, and a name for it names neither.
        text = (
            "save.P = randomInt(0, floor(save.LongNameHere[0] / 10) + 1)\n"
            "save.Q = randomInt(0, floor(save.LongNameHere[0] / 10) + 1)\n"
            "return randomInt(0, floor(save.LongNameHere[0] / 10) + 1)"
        )
        assert "= 0, floor" not in simplify(text)


class TestAValueIsNamedOnlyWhereItIsAWholeOperand:
    def test_a_value_is_not_named_inside_a_tighter_operator(self) -> None:
        # `RoyalG.OutpostROGbon`: `1 + X` is spelled at the front of
        # `1 + X * 10`, where `X` belongs to the `*`. Naming it there printed
        # `(1 + X) * 10` -- `value * 10` with `1 + ` inside the name.
        x = "max(1, save.RoyalG[4] - 6) / (40 + max(1, save.RoyalG[4] - 6))"
        text = (
            f"if save.T == 0:\n    return 1 + {x} * 10\n"
            f"elif save.T == 1:\n    return 1 + {x} * 2\n"
            f"return 1 + {x}"
        )
        simplified = simplify(text)
        assert "value = 1 + " not in simplified
        assert "return 1 + " in simplified

    def test_a_value_is_not_named_after_an_operator_of_its_own_strength(self) -> None:
        # `z - x + y` is `(z - x) + y`, and `x + y` is not an operand of it.
        first = "save.P = save.Z - save.LongName[0] + save.OtherLongName[1]"
        text = (
            f"{first}\n"
            "save.Q = 2 * (save.LongName[0] + save.OtherLongName[1])\n"
            "save.R = 3 * (save.LongName[0] + save.OtherLongName[1])\n"
            "return 4 * (save.LongName[0] + save.OtherLongName[1])"
        )
        assert first in simplify(text).split("\n")


class TestAValueThatActsIsNotNamed:
    def test_an_assignment_is_not_a_value(self) -> None:
        # The Lab's chip rotation: the whole line `this._DN2 = floor(...)` was
        # named, moved above the `makeRandom` that seeds it, and each of its
        # lines left as a bare `value`.
        text = (
            "FirebaseStorage.makeRandom(round(this._DN1))\n"
            "this._DN2 = floor(1000 * FirebaseStorage.getRandom())\n"
            "FirebaseStorage.makeRandom(round(this._DN1 + 500))\n"
            "this._DN2 = floor(1000 * FirebaseStorage.getRandom())\n"
            "FirebaseStorage.makeRandom(round(this._DN1 + 1000))\n"
            "this._DN2 = floor(1000 * FirebaseStorage.getRandom())"
        )
        assert simplify(text) == text

    def test_a_call_is_not_shared_across_a_call_made_for_its_effect(self) -> None:
        # `makeRandom` changes what the next call reads, and nothing in the
        # text says which calls it reaches.
        value = "Breeding('PetUpgBONUS', '0', 6, 0) / 100 + save.LongName[0] * 2"
        text = (
            f"save.P = {value}\n"
            "doSomething(1)\n"
            f"save.Q = {value}\n"
            f"return {value}"
        )
        assert "_value" not in simplify(text)


def test_the_name_goes_under_the_write_even_past_a_block() -> None:
    # `CauldronStats.LiquidCap` sets `cache.DNSM.CauldStatDNh20` below two
    # `if`s and reads it in every branch after that. Stopping the search at the
    # first block put the name above the write, where it stood for a value the
    # rule had not yet worked out.
    text = (
        "if save.X > 0:\n"
        "    save.Y = 1\n"
        "cache.DNSM.A = save.Boats[0]\n"
        "save.P = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
        "save.Q = (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)\n"
        "return (5 + 4 * cache.DNSM.A) * pow(1.1, cache.DNSM.A)"
    )
    lines = simplify(text).split("\n")
    assert lines.index("cache.DNSM.A = save.Boats[0]") < next(
        at for at, line in enumerate(lines) if line.startswith("A_value = ")
    )
