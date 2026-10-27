"""A description is not a bonus, and a row's text is read from its effect field.

Everything here defends one line. A meal's `description` is "Do I smell
gratitude? Oh, no, that's colonialization..." and its effect is in `bonusText`;
fifty-two repositories have a description and no bonus field beside it, and only
somebody reading them says which kind each is. A page drawing a bonus's text
from every `description` in the export would publish jokes as upgrades.
"""

from __future__ import annotations

import pytest

from idleonwikibot.repos._core.overrides import (
    BonusShape,
    BonusVerdict,
    _bonus_field,
    bonus_fields,
)


def test_a_repository_whose_description_is_the_effect_is_read() -> None:
    # The mirror image, and why the file cannot be a rule about field names:
    # `AlchemyBubbleRepo` has no flavour field at all and its `description` is the bonus.
    assert bonus_fields()["AlchemyBubbleRepo", "description"].verdict is BonusVerdict.Effect
    assert bonus_fields()["CookingMealRepo", "description"].verdict is BonusVerdict.Flavour


def test_every_effect_field_names_a_shape() -> None:
    for (repository, path), entry in bonus_fields().items():
        assert entry.reason.strip(), f"{repository}.{path} states no reason"
        assert entry.shape in BonusShape


def test_a_mixed_field_is_readable_and_an_effect_field_is_not_the_same_thing() -> None:
    # Mixed is read, because the lamp writes its wishes after a paragraph of the
    # genie declining them; what it costs is certainty, and the matcher pays it.
    mixed = bonus_fields()["LampWishRepo", "desc"]
    assert mixed.verdict is BonusVerdict.Mixed
    assert mixed.readable
    assert not mixed.states_effect


def test_a_half_written_entry_is_refused() -> None:
    with pytest.raises(ValueError):
        _bonus_field({"repository": "X", "path": "y", "verdict": "Effect"})
    with pytest.raises(ValueError):
        _bonus_field(
            {
                "repository": "X",
                "path": "y",
                "verdict": "Somethingelse",
                "shape": "prose",
                "rows": 1,
                "marked": 0,
                "reason": "because",
            }
        )
    with pytest.raises(ValueError):
        _bonus_field(
            {
                "repository": "X",
                "path": "y",
                "verdict": "Effect",
                "shape": "prose",
                "rows": 1,
                "marked": 0,
                "reason": "   ",
            }
        )
