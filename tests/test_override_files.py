"""Every override file has one model under ``models/overrides/``, and fits it."""

from __future__ import annotations

import pytest

from idleonwikibot.models._core.override_row import OverrideFile
from idleonwikibot.repos._core.overrides.files import file_models, override_file
from idleonwikibot.repos._core.overrides.loader import FOLDER_OF

MODELS = file_models()


def test_every_override_file_has_one_model_in_its_folder() -> None:
    assert sorted(MODELS) == sorted(FOLDER_OF)
    misplaced = [stem for stem, model in MODELS.items() if f".overrides.{FOLDER_OF[stem]}." not in model.__module__]
    assert not misplaced


@pytest.mark.parametrize("stem", sorted(FOLDER_OF))
def test_each_override_file_fits_its_model(stem: str) -> None:
    model = MODELS[stem]
    assert isinstance(override_file(model), OverrideFile)
