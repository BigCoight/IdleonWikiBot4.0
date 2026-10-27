"""``docs/library.md`` is the catalogue of shared helpers and never lags the code."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools import library

pytestmark = pytest.mark.guard


def test_the_catalogue_is_current() -> None:
    assert library.LIBRARY_FILE.read_text(encoding="utf-8") == library.render(), (
        "docs/library.md is out of date: run `python -m idleonwikibot library` and commit it"
    )


def test_the_catalogue_stays_short() -> None:
    assert len(library.render().splitlines()) <= 400


def test_every_named_module_exists() -> None:
    for entries in library.NEEDS.values():
        for entry in entries:
            assert library._modules(entry), entry
            assert all(path.exists() for path in library._modules(entry)), entry


def test_a_summary_is_the_first_sentence() -> None:
    assert library._sentence("Reads a thing. Then more.\n\nBody.") == "Reads a thing"
    assert library._sentence(None) == ""
