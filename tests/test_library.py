"""The catalogues of shared helpers in ``docs/`` never lag the code."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools import library

pytestmark = pytest.mark.guard


def test_the_catalogues_are_current() -> None:
    for path in library.CATALOGUES:
        assert path.read_text(encoding="utf-8") == library.render(path), (
            f"docs/{path.name} is out of date: run `python -m idleonwikibot library` and commit it"
        )


def test_each_catalogue_stays_short() -> None:
    for path in library.CATALOGUES:
        assert len(library.render(path).splitlines()) <= 400, path.name


def test_every_named_module_exists() -> None:
    for entries in (listed for _, needs in library.CATALOGUES.values() for listed in needs.values()):
        for entry in entries:
            assert library._modules(entry), entry
            assert all(path.exists() for path in library._modules(entry)), entry


def test_a_summary_is_the_first_sentence() -> None:
    assert library._sentence("Reads a thing. Then more.\n\nBody.") == "Reads a thing"
    assert library._sentence(None) == ""
