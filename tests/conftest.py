"""Fixtures shared across the suite.

``Decipherer("1.19")`` parses roughly 24 MB of the installed game's minified
JavaScript, about 8 seconds a time. It used to be constructed independently in
five places over three files -- three times inside test bodies in
``test_logic.py``, once in ``test_logic_markdown.py``, and once in a
module-scoped fixture in ``test_residue.py`` -- so the suite paid that parse
five times over for the same bundle. One session-scoped fixture makes it once.
"""

from __future__ import annotations

import pytest

from idleonwikibot.extract.source import GameNotFound
from idleonwikibot.logic.report import Decipherer
from idleonwikibot.store.archive import Archive


@pytest.fixture(scope="session")
def newest_capture_label() -> str:
    """The label of the archive's most recent capture -- not a pinned string.

    Task 31: the corpus used to be named directly (``Version("1.19")``) in
    over a dozen tests, and when 1.19 was destroyed (decision 140) every one
    of them broke at once, because a lost capture and a lost *label* were the
    same event. Asking the archive instead means the suite always exercises
    whatever is actually there, and a future loss or relabel costs one
    capture's worth of test data, not thirty tests.

    Session-scoped: ``Archive().entries()`` reads and parses
    ``archive/index.json`` plus ``overrides/versions.toml`` fresh each call,
    and nothing a test does to the returned label should change what a later
    test sees.
    """
    entries = Archive().entries()
    if not entries:
        pytest.skip("no capture in the archive")
    return entries[-1].label


@pytest.fixture(scope="session")
def real_decipherer() -> Decipherer:
    """``Decipherer("1.19")`` over whatever build is installed, parsed once.

    Not a pinned corpus: the ``version`` argument only selects which annotation
    overrides ``"1.19"`` names, and the bundle itself is always
    ``load_bundle()``, reading whatever Steam has on disk. Every test drawing on
    this fixture is a statement about today's installed build, and it is shared
    read-only -- nothing a test does to the returned ``Decipherer`` should carry
    meaning between tests, since every other test in the run session sees the
    same instance.

    The caught exceptions are deliberately narrow. A bare ``except Exception``
    here would read a genuine bug in ``Decipherer`` itself -- a bad signature, a
    broken import -- as "game not installed" and skip every test that depends on
    this fixture, silently, for the whole session.
    """
    try:
        return Decipherer("1.19")
    except (GameNotFound, FileNotFoundError, OSError):  # pragma: no cover
        pytest.skip("game bundle not available")
