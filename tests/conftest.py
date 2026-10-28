"""Fixtures shared across the suite.

Deciphering the installed game parses roughly 24 MB of minified JavaScript,
about 8 seconds a time. It used to be constructed independently in five places
over three files -- three times inside test bodies in ``test_logic.py``, once in
``test_logic_markdown.py``, and once in a module-scoped fixture in
``test_residue.py`` -- so the suite paid that parse five times over for the same
bundle. One session-scoped fixture makes it once.
"""

from __future__ import annotations

import json
import shutil
from collections.abc import Callable, Iterable, Mapping
from functools import cache
from pathlib import Path
from typing import TYPE_CHECKING

import cuts
import pytest

from idleonwikibot.paths import EXPORTED_ROOT, REPO_ROOT, SECTIONS_ROOT, main_checkout
from idleonwikibot.repos._core.version import Version

# The pipeline's modules are imported where a fixture uses them: collecting one test
# file pays for what that file reads (the extractor alone takes over a second to import).
if TYPE_CHECKING:
    from idleonwikibot.core.logic.report import Decipherer
    from idleonwikibot.core.wiki.source import Source


def _built(root: Path) -> Path:
    """``root`` where this checkout holds a build under it (a folder named like
    ``1.22``); otherwise the main checkout's. A worktree has no builds of its
    own, and its tests read the builds the main checkout extracted, which no
    test writes."""
    if root.is_dir() and any(one.is_dir() and one.name[:1].isdigit() for one in root.iterdir()):
        return root
    return main_checkout(REPO_ROOT) / root.relative_to(REPO_ROOT)


#: The extracted and exported builds the tests read.
SECTIONS = _built(SECTIONS_ROOT)
EXPORTED = _built(EXPORTED_ROOT)

#: What a skip says when the build a test names is not extracted here, and the
#: string :func:`pytest_terminal_summary` finds it again by. The message and its
#: reader sit one constant apart deliberately: the summary runs in the
#: controlling process and ``-n auto`` puts every test in a worker, so a counter
#: filled by the helpers below would be filled in the wrong process and the
#: summary would always print nothing. Reports come back from a worker; module
#: globals do not.
NOT_EXTRACTED = "{label} is not extracted in this checkout"

#: The same, for what `export` writes rather than what `extract` writes.
NOT_EXPORTED = "{label} has not been exported in this checkout"

#: What a skip says when a build's directory is there and its contents are not.
#: Worded as its own case rather than folded into :data:`NOT_EXTRACTED`, because
#: the two are fixed by different commands: one build was never extracted here,
#: the other was extracted and interrupted, and the second needs the directory
#: cleared before the same command will do anything.
HALF_EXTRACTED = "{label} is half-extracted in this checkout, missing {what}"

#: What a skip says when the installed game itself could not be read. Its own
#: wording because the two are fixed differently and used to share one: a
#: worktree holding no sections skipped with "game bundle not available", which
#: was untrue in both halves -- the bundle was there and the sections were what
#: was missing -- and the run then reported ninety skips with nothing to act on.
NO_BUNDLE = "the installed game could not be read"

def _newest_label() -> str | None:
    """The newest build extracted here, in the archive's order."""
    from idleonwikibot.core.extract.runner import MANIFEST
    from idleonwikibot.core.store.archive import Archive

    held = [one.label for one in Archive().in_build_order() if (SECTIONS / one.label / MANIFEST).is_file()]
    return held[-1] if held else None


#: The build the real-corpus checks read: the newest extracted, its own bundle
#: annotated against its own sections. Named here rather than in the fixture
#: because :func:`pytest_terminal_summary` has to recognise its skip in order
#: to say the corpus went unchecked.
def real_corpus() -> str:
    """The label of the build the real-corpus checks read, or "no build" (read when first asked, not on import)."""
    return _newest_label() or "no build"

#: How many missing section names a skip lists before it stops. A half-extracted
#: build is usually missing hundreds, and a reason that prints all of them
#: buries the summary it is part of.
NAMED_MISSING = 3


@cache
def _missing_sections(directory: Path) -> tuple[str, ...]:
    """Sections the build's own manifest claims, and its directory lacks.

    **The manifest is the marker, and it is written last.** `extract` writes it
    after every pass has run (`extract.runner.extract_all`), so a directory
    holding one has been through the whole pipeline, and a directory without one
    was interrupted -- whatever else is in it. That is the difference an
    `is_dir()` test cannot see, and the reason a half-extracted build used to
    pass as present and then fail its tests as though the data were wrong.

    Only the sections the manifest recorded as `extracted` are looked for. The
    empty and failed ones have no file by design, and expecting them would
    report every complete build as half a build.

    Cached per directory: the manifest names 719 sections and every test that
    asks for a build asks through here.
    """
    from idleonwikibot.core.extract.runner import MANIFEST
    from idleonwikibot.core.extract.sections import safe_filename

    manifest = directory / MANIFEST
    if not manifest.is_file():
        return ()
    payload = json.loads(manifest.read_text(encoding="utf-8"))
    return tuple(
        str(section["name"])
        for section in payload.get("sections", [])
        if section.get("status") == "extracted"
        and not (directory / f"{safe_filename(str(section['name']))}.json").is_file()
    )


@pytest.fixture(scope="session")
def extracted() -> Callable[[str], Version]:
    """Look up one named build's sections, skipping where they are not here.

    **For cutting and for the newest build only.** A test does not read a build
    by number: its exact values come from a cut (``cut``, `tests/cuts.py`) and
    what holds on every build from ``newest``. With ``--cut-fixtures`` the build
    returned records what the module reads, which is how a cut is made;
    `build_readers.txt` lists the files not yet moved, and only shrinks.

    **Skip, never fail.** `generated/` is regenerable and routinely incomplete,
    so a checkout that has not extracted a build has nothing to say about it. A
    worktree reads the main checkout's builds.

    Session-scoped so a module-scoped fixture can take it.

    Returns:
        ``extracted(label, strict=False) -> Version``.
    """

    def look_up(label: str, strict: bool = False) -> Version:
        from idleonwikibot.core.extract.runner import MANIFEST

        directory = SECTIONS / label
        if not (directory / MANIFEST).is_file():
            # Not `directory.is_dir()`: a directory that exists and is half
            # written passes that, and the tests then run against data that is
            # not there and fail as though the data were wrong -- the opposite
            # of what this skip is for.
            pytest.skip(NOT_EXTRACTED.format(label=label))
        missing = _missing_sections(directory)
        if missing:
            named = ", ".join(sorted(missing)[:NAMED_MISSING])
            more = len(missing) - NAMED_MISSING
            pytest.skip(
                HALF_EXTRACTED.format(
                    label=label,
                    what=f"{named} and {more} more" if more > 0 else named,
                )
            )
        if cuts.RECORDER is not None:
            return cuts.RecordingVersion(label, SECTIONS, strict=strict)
        return Version(label, SECTIONS, strict=strict)

    return look_up


@pytest.fixture(scope="session")
def newest(extracted: Callable[..., Version]) -> Callable[[], Version]:
    """The newest build extracted here, in the archive's order, unnamed: what an
    invariant test reads, since what it checks holds on every build."""

    def look_up() -> Version:
        label = _newest_label()
        if label is None:
            pytest.skip(NOT_EXTRACTED.format(label="no build"))
        return extracted(label)

    return look_up


@pytest.fixture(scope="session")
def newest_export(exported: Callable[[str], Path]) -> Callable[[], Path]:
    """What `export` wrote for the newest extracted build, unnamed."""

    def look_up() -> Path:
        label = _newest_label()
        if label is None:
            pytest.skip(NOT_EXPORTED.format(label="no build"))
        return exported(label)

    return look_up


@pytest.fixture(scope="module")
def cut(request: pytest.FixtureRequest) -> Callable[..., Version]:
    """The build this module's values were cut from (`tests/cuts.py`):
    ``cut()``, or ``cut(nth)`` where the module holds several, 0 the oldest."""
    module = Path(str(request.module.__file__)).stem

    def look_up(nth: int | str | None = None) -> Version:
        held = cuts.cut(module, nth)
        if cuts.RECORDER is not None:
            # Cutting again: the live build the cut came from, recorded.
            return cuts.RecordingVersion(held.version, SECTIONS)
        return held

    return look_up


@pytest.fixture(scope="module")
def cut_build(cut: Callable[..., Version]) -> Version:
    """The build this module's values were cut from."""
    return cut()


@pytest.fixture(scope="module")
def cut_source(cut: Callable[..., Version]) -> Source:
    """The cut build as a subject's `Source`."""
    from idleonwikibot.core.wiki.source import Source

    return Source.for_version(cut())


@pytest.fixture
def tmp_build(tmp_path: Path) -> Callable[..., Version]:
    """Makes a throwaway build: ``tmp_build(Section=rows, ...)`` writes each section as JSON."""

    def make(**sections: object) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True, exist_ok=True)
        for name, payload in sections.items():
            directory.joinpath(f"{name}.json").write_text(json.dumps(payload), encoding="utf-8")
        return Version("1.00", tmp_path)

    return make


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--cut-fixtures", action="store_true",
        help="Record what each module reads of a real build and write it to tests/fixtures/builds (with -n0).",
    )


def pytest_configure(config: pytest.Config) -> None:
    if config.getoption("--cut-fixtures"):
        if getattr(config.option, "numprocesses", None):
            raise pytest.UsageError("--cut-fixtures records in one process: add -n0")
        cuts.RECORDER = cuts.Recorder()
        cuts.watch_pictures()


def pytest_runtest_setup(item: pytest.Item) -> None:
    if cuts.RECORDER is not None:
        cuts.RECORDER.module = Path(str(item.fspath)).stem


def pytest_sessionfinish(session: pytest.Session) -> None:
    if cuts.RECORDER is not None:
        for one in cuts.write(cuts.RECORDER, SECTIONS):
            print(f"cut {one.relative_to(cuts.FIXTURES)}")


@pytest.fixture(scope="session")
def exported() -> Callable[[str], Path]:
    """One named build's exported output, or a skip where it was never written.

    The same rule as :func:`extracted`, for the half of `generated/` that
    `export` writes.
    """

    def look_up(label: str) -> Path:
        directory = EXPORTED / label
        if not directory.is_dir():
            pytest.skip(NOT_EXPORTED.format(label=label))
        return directory

    return look_up


def pytest_terminal_summary(terminalreporter: pytest.TerminalReporter) -> None:
    """Name every build a test asked for and this checkout does not hold, and
    say outright when the real corpus was not one of the things checked.

    A skip count says how many checks did not happen; it does not say what would
    make them happen, and a bare run does not print the reasons at all. Without
    this, a checkout missing one capture quietly stops checking twenty-odd
    things and still reports success.

    **The corpus line is separate because a passing run without it is not a
    passing run**, and the count alone does not say so. Task A115 grew the corpus
    by a hundred rules, took the engine-namespace residue from 22 to 28, and
    shipped on a worktree run of ``3346 passed, 90 skipped`` -- the two checks
    that would have caught it were among the ninety.

    Read off the skip reports rather than off a counter, because those are what
    ``-n auto`` brings back from the workers.
    """
    missing: dict[str, int] = {}
    unread = 0
    for report in terminalreporter.stats.get("skipped", []):
        longrepr = getattr(report, "longrepr", None)
        if not isinstance(longrepr, tuple) or len(longrepr) != 3:
            continue
        reason = str(longrepr[2])
        if NO_BUNDLE in reason:
            unread += 1
            continue
        for wording in (NOT_EXTRACTED, NOT_EXPORTED, HALF_EXTRACTED):
            # Up to the next placeholder, not to the end: a half-extracted skip
            # names what it was missing, so the whole tail never matches.
            tail = wording.partition("{label}")[2].partition("{")[0]
            if tail in reason:
                label = reason.split(tail)[0].removeprefix("Skipped: ").strip()
                missing[label] = missing.get(label, 0) + 1
    write = terminalreporter.write_line
    if missing:
        write("")
        write("builds a test names and this checkout does not hold:")
        for label, count in sorted(missing.items()):
            write(f"  {label:<8} {count} test(s) skipped")
        write("  bring one in with:")
        write(
            "    python -m idleonwikibot extract --version <label> "
            "--pak <that build's default.pak>"
        )
    blind = (missing.get(real_corpus(), 0) if missing else 0) + unread
    if blind:
        write("")
        write(f"THE REAL CORPUS WAS NOT CHECKED: {blind} test(s) skipped for it.")
        write("  This run says nothing about the corpus's size, its residue, or")
        write("  whether a rule still reads as pseudocode. It is not a green run.")


@pytest.fixture(scope="session")
def real_decipherer() -> Decipherer:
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
    the corpus. It names its build outright now, as every other test that needs
    a real one does.

    Shared read-only -- nothing a test does to the returned ``Decipherer`` should
    carry meaning between tests, since every other test in the session sees the
    same instance.

    The caught exceptions are deliberately narrow. A bare ``except Exception``
    here would read a genuine bug in ``Decipherer`` itself -- a bad signature, a
    broken import -- as "game not installed" and skip every test that depends on
    this fixture, silently, for the whole session.
    """
    from idleonwikibot.core.extract.runner import MANIFEST
    from idleonwikibot.core.extract.source import GameNotFound
    from idleonwikibot.core.logic.report import Decipherer
    from idleonwikibot.core.store.archive import Archive

    corpus = real_corpus()
    if not (SECTIONS / corpus / MANIFEST).is_file():
        # Which of the two is missing, decided before the parse rather than out
        # of whatever the constructor raised. A fresh worktree lacks the
        # sections and a machine without the game lacks the bundle; one command
        # fixes each, and they are not the same command.
        pytest.skip(NOT_EXTRACTED.format(label=corpus))
    try:
        archive = Archive()
        bundle = archive.read_bundle(next(one.sha256 for one in archive.in_build_order() if one.label == corpus))
        return Decipherer(corpus, bundle=bundle, sections_root=SECTIONS)
    except (GameNotFound, FileNotFoundError, OSError):  # pragma: no cover
        pytest.skip(NO_BUNDLE)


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
        ``repos.overrides.loader.OVERRIDES_DIR``.
    """
    from idleonwikibot.repos._core import overrides as table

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


@pytest.fixture(autouse=True)
def _no_wiki_pacing(monkeypatch: pytest.MonkeyPatch) -> None:
    """Tests never wait on the wiki's pacing (core/wiki/pacing.py) and never touch its shared state file."""
    monkeypatch.setenv("IDLEON_WIKI_WRITE_GAP", "0")
    monkeypatch.setenv("IDLEON_WIKI_RENDER_GAP", "0")
