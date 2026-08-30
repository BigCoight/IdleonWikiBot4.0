"""Fixtures shared across the suite.

Deciphering the installed game parses roughly 24 MB of minified JavaScript,
about 8 seconds a time. It used to be constructed independently in five places
over three files -- three times inside test bodies in ``test_logic.py``, once in
``test_logic_markdown.py``, and once in a module-scoped fixture in
``test_residue.py`` -- so the suite paid that parse five times over for the same
bundle. One session-scoped fixture makes it once.
"""

from __future__ import annotations

import shutil
from collections.abc import Iterable, Mapping
from pathlib import Path

import pytest

from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.sweep import parse_list
from idleonwikibot.paths import SECTIONS_ROOT


@pytest.fixture(scope="session")
def newest_capture_label() -> str:
    """The label of the archive's most recent capture -- not a pinned string.

    **No test names a capture.** A label written into a test file over a dozen
    times means a lost capture and a lost *label* are the same event, and every
    one of those tests breaks at once. Asking the archive instead means the suite always exercises
    whatever is actually there, and a future loss or relabel costs one
    capture's worth of test data, not thirty tests.

    Session-scoped: ``Archive().entries()`` reads and parses
    ``archive/index.json`` plus ``overrides/archive/versions.toml`` fresh each call,
    and nothing a test does to the returned label should change what a later
    test sees.

    A capture's label and the directory it was extracted under are not always
    the same string. `update` extracts under the label; the depot sweep extracts
    under the short hash, because a swept build has no name until the run ends.
    So the newest capture is asked for the name that `sections/` actually holds,
    and a capture whose sections have been cleaned away is passed over rather
    than skipping the whole suite -- otherwise recovering one old build turns
    thirty tests red.
    """
    for entry in _newest_first(Archive().entries()):
        for name in (entry.label, entry.directory):
            if (SECTIONS_ROOT / name).is_dir():
                return name
    pytest.skip("no capture in the archive with extracted sections")


def _newest_first(entries: list[VersionEntry]) -> list[VersionEntry]:
    """The archive's captures, newest build first.

    Not capture order, which is what `entries()` gives and what this used to
    take the last of. Those agreed only while the archive grew forwards. The
    depot sweep on 2026-08-28 back-filled it with builds from 1.05 onwards, so
    the last capture became the *oldest* build and this fixture handed thirty
    tests a five-year-old corpus that does not have the rows they check.

    Publication order comes from the manifest list, the same source the sweep's
    naming pass uses. A capture whose manifest the list does not mention keeps
    its capture-order position, behind everything the list can date.
    """
    listing = Path("docs/steam-manifests.md")
    when = (
        {one.gid: one.when for one in parse_list(listing.read_text(encoding="utf-8"))}
        if listing.is_file()
        else {}
    )
    dated = [one for one in entries if one.manifest in when]
    dated.sort(key=lambda one: when[str(one.manifest)], reverse=True)
    return dated + [one for one in reversed(entries) if one.manifest not in when]


@pytest.fixture(scope="session")
def real_decipherer(newest_capture_label: str) -> Decipherer:
    """The installed build, deciphered once and annotated against its own sections.

    The bundle is always ``load_bundle()``, whatever Steam has on disk, so every
    test drawing on this fixture is a statement about today's installed build.
    The ``version`` argument chooses which extracted sections the *annotator*
    resolves index names in, and it used to be the string ``"1.19"``.

    That was the mismatch ``cli/logic.py`` refuses at the command line, running
    unremarked inside the suite: today's bundle annotated against the previous
    build's tables. It went unnoticed while ``generated/sections/1.19`` still
    existed, and turned into 17 tests skipping with "game bundle not available"
    the moment it did not -- a message that was untrue in both halves, since the
    bundle was there and the corpus was not the thing missing.

    Measured before repointing it: all 17 pass against ``1.20a`` and not one
    asserts a 1.19 value, which is what it means to say the argument never chose
    the corpus. Every other test that needs a real build asks
    :func:`newest_capture_label` for the same reason.

    Shared read-only -- nothing a test does to the returned ``Decipherer`` should
    carry meaning between tests, since every other test in the session sees the
    same instance.

    The caught exceptions are deliberately narrow. A bare ``except Exception``
    here would read a genuine bug in ``Decipherer`` itself -- a bad signature, a
    broken import -- as "game not installed" and skip every test that depends on
    this fixture, silently, for the whole session.
    """
    try:
        return Decipherer(newest_capture_label)
    except (GameNotFound, FileNotFoundError, OSError):  # pragma: no cover
        pytest.skip("game bundle not available")


def fake_overrides(
    root: Path,
    *,
    copy: Iterable[str] = (),
    write: Mapping[str, str] | None = None,
) -> Path:
    """Build a stand-in ``overrides/`` tree under ``root``, folders and all.

    A test that fakes one override file has to put it where
    :func:`repos.overrides.path_of` will look, which is inside the folder its
    stem is declared in. Doing that by hand in each test means every test knows
    the layout, and the day a file moves folders they all break at once for a
    reason none of them is about.

    Args:
        root: Directory to build under. ``root / "overrides"`` is created.
        copy: Stems to copy from the real tree, unchanged. A split stem copies
            its whole directory.
        write: Stem to file contents, for the ones a test is inventing. A split
            stem's text is written as a single file inside its directory, which
            reads back the same way.

    Returns:
        The fake ``overrides`` directory, ready to monkeypatch over
        ``repos.overrides.OVERRIDES_DIR``.
    """
    from idleonwikibot.repos import overrides as table

    fake = root / "overrides"
    fake.mkdir(exist_ok=True)
    for stem in copy:
        source = table.path_of(stem)
        target = fake / table.FOLDER_OF[stem] / source.name
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            shutil.copytree(source, target, dirs_exist_ok=True)
        elif source.exists():
            shutil.copy(source, target)
    for stem, text in (write or {}).items():
        folder = fake / table.FOLDER_OF[stem]
        if stem in table.SPLIT_STEMS:
            folder = folder / stem
            target = folder / "written.toml"
        else:
            target = folder / f"{stem}.toml"
        folder.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return fake
