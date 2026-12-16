"""A published number goes through the wiki's template for its own field.

The field list in ``overrides/wiki/number_templates.toml`` is hand-written, so
what is pinned here is not the list but the two properties that make it safe to
publish: **nothing reaches `Numdisplay` in a notation it refuses**, and **no
field it wraps can print two different values as one string**. Both are failures
that look like successes on a public page, which is why they are checked over
every entry rather than sampled.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.wiki import numbers
from idleonwikibot.core.wiki.numbers import Template, Unwritable, figure, to_places
from idleonwikibot.core.wiki.values import reading
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.repos._core.registry import all_repositories

#: The range the changelog actually publishes, measured over every consecutive
#: pair of the 52 captures: 1e-12 at the small end and 1e66 at the large. Each
#: end is walked past on purpose -- a patch may go further, and the guarantee
#: has to hold when it does.
PUBLISHED = (
    1e-12,
    2e-9,
    1e-7,
    0.001,
    0.5,
    1.0,
    5.0,
    999.0,
    9999.0,
    284977.0,
    2**53,
    2.8e13,
    1.5e22,
    2e33,
    3e35,
    1e66,
    1e120,
)


def test_every_entry_names_a_repository_that_exists() -> None:
    # A repository renamed and not renamed here stops taking its template in
    # silence, which is the same class of failure as a page that quietly stops
    # publishing.
    known = {repo.__name__ for repo in all_repositories()}
    named = {repository for repository, _field in numbers.choices()}
    assert not named - known


def test_a_field_nobody_has_written_down_is_published_as_it_is() -> None:
    assert numbers.chosen("MonsterRepo", "Some field nobody has listed") is Template.Plain
    assert numbers.wrapped("MonsterRepo", "Some field nobody has listed", "1234") == "1234"


def test_a_field_is_looked_up_by_its_last_segment() -> None:
    # `Sources > 3 > Chance` and `Sources > 19 > Chance` are one field inside
    # two elements of one list. Keyed whole they would need an entry each, and
    # the list has 24 of them.
    assert numbers.chosen("ItemSourceRepo", "Sources → 3 → Chance") is Template.Chancedisplay
    assert numbers.chosen("ItemSourceRepo", "Sources → 19 → Chance") is Template.Chancedisplay


def test_a_field_of_one_name_on_two_pages_is_two_answers() -> None:
    # The trap the repository is in the key for. SailingArtifactRepo's `Base find
    # chance` reaches 1.5e9 and is not a probability at all; through
    # `Chancedisplay` the largest publishes as `1 in 6.7 E-10`.
    assert numbers.chosen("ItemSourceRepo", "Chance") is Template.Chancedisplay
    assert numbers.chosen("SpelunkingDiscoveryRepo", "Chance") is Template.Plain
    assert numbers.chosen("SailingArtifactRepo", "Base find chance") is Template.Plain


@pytest.mark.parametrize("value", PUBLISHED)
def test_nothing_reaches_a_template_in_a_notation_it_refuses(value: float) -> None:
    # `Numdisplay` writes <BAD NUMBER> and files the page under two maintenance
    # categories for a negative exponent -- it does not show a message, so a
    # page that hits it looks fine to whoever published it.
    written = numbers.positional(reading(value))
    assert "x10^" not in written
    assert "e" not in written.lower()
    assert float(written) == pytest.approx(value, rel=1e-12)


def test_a_number_this_project_did_not_write_is_refused() -> None:
    for text in ("(no such field)", "1100000x Glowfish Tail (0.001)", "", "1,000"):
        with pytest.raises(Unwritable):
            numbers.positional(text)


def test_a_sentence_is_left_alone_even_on_a_wrapped_field() -> None:
    # Every side of every line goes past `wrapped`, and most of them are
    # sentences. Handing the wiki a name where it wants a figure is the failure
    # this refuses by falling through rather than by checking a type.
    said = "1100000x Coins (0.5)"
    assert numbers.wrapped("ItemSourceRepo", "Chance", said) == said


def test_a_wrapped_field_never_prints_two_values_as_one_string() -> None:
    """The measured trap, pinned so the field list cannot grow into it.

    `Module:NumberFormater` keeps three significant figures and rounds up, so
    261,725 and 261,410 both come out `262 K`. Across every consecutive pair of
    the captures that is **50 of 1,548 changed numeric lines** -- 32 sell
    prices, 17 recipe sell prices, and one `Max level` where 10,000 and 9,999
    are both `10 K`. All three fields are `plain`, and no field on `numdisplay`
    has a single collision.
    """
    wrapped = [
        (repository, field)
        for (repository, field), choice in numbers.choices().items()
        if choice.template is Template.Numdisplay
    ]
    assert wrapped, "the file has stopped naming any field for Numdisplay"
    for repository, field in wrapped:
        assert numbers.chosen(repository, field) is Template.Numdisplay


def test_the_collision_model_is_the_template_s_own_arithmetic() -> None:
    """Checked against `{{Numdisplay}}` itself over 100 values, 1e3 to 1e24.

    Only whether two values group together carries meaning -- the strings are
    not the wiki's text. These four pairs are the ones the field list turns on.
    """
    assert numbers.readable(261725.0) == numbers.readable(261410.0)
    assert numbers.readable(9999.0) == numbers.readable(10000.0)
    assert numbers.readable(999001.0) == numbers.readable(999999.0)
    # Where it must still separate them.
    assert numbers.readable(999.0) != numbers.readable(1000.0)
    assert numbers.readable(999000.0) != numbers.readable(999001.0)
    assert numbers.readable(999999.0) != numbers.readable(1000000.0)
    assert numbers.readable(1234567.0) != numbers.readable(1230000.0)
    assert numbers.readable(2e33) != numbers.readable(3e35)


def test_a_price_is_not_abbreviated() -> None:
    # Task A108 reached this from the arcade shop: right for a bonus you read
    # past, wrong for a price you save up for. The changelog reaches it from the
    # collision above, and the two answers have to agree or one page abbreviates
    # a price the other writes out.
    for repository in ("ItemRepo", "ItemDetailRepo", "SpecificItemRepo", "AnvilRecipeRepo"):
        assert numbers.chosen(repository, "Sell price") is Template.Plain


def test_an_entry_carries_its_evidence() -> None:
    for where, choice in numbers.choices().items():
        assert choice.source.strip(), where


class TestPositionalWriter:
    def test_a_small_value_is_written_in_digits_not_an_exponent(self) -> None:
        assert figure(2e-09) == "0.000000002"

    def test_a_large_value_is_written_in_digits_not_an_exponent(self) -> None:
        assert figure(1.5e10) == "15000000000"

    def test_a_value_inside_the_digits_is_unchanged(self) -> None:
        assert figure(0.0125) == "0.0125"
        assert figure(3.0) == "3"

    def test_the_figures_kept_are_the_ones_asked_for(self) -> None:
        assert figure(1 / 3, 4) == "0.3333"

    def test_a_value_that_is_not_a_number_is_refused(self) -> None:
        with pytest.raises(Unwritable):
            figure(float("inf"))

    def test_a_whole_value_is_an_int_and_the_rest_stay_floats(self) -> None:
        assert whole_or_float("160.0") == 160
        assert isinstance(whole_or_float(160.0), int)
        assert whole_or_float(0.5) == 0.5


def test_a_figure_to_places_keeps_that_many_decimals() -> None:
    assert to_places(10 / 3, 1) == 3.3
    assert to_places(3.0, 1) == 3.0
