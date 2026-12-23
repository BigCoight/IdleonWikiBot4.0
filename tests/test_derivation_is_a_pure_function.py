"""Deriving one build twice gives one answer.

Re-derivation exists so that a comparison is about the game rather than about
our own models, and every surface that offers one rests on this: the pipeline
over a bundle and a pak, at a given format and renderer version, is a function.
Run it twice on the same inputs and the four artefacts are the same bytes.
Nothing else in this project states that, and while nothing did, the same class
of defect was found twice in two different passes and fixed both times as though
it belonged to the pass.

**The two derivations have to be in two processes.** Python seeds its string
hashing once per process, so a set's iteration order is fixed for the life of
one and differs between runs -- which means two derivations inside one pytest
process agree whether the code is a function or not, and a test written that way
is green against exactly the fault it is here to catch. The seeds are named
rather than left to the interpreter, so a failure reproduces from the same
command.

The cheap half of the invariant is the deciphered text, which is where an
unordered pass has reached the output twice now; the whole of it is all four
artefacts, and that costs two pipeline runs. Both are here, and with them the
fast check that no two builds can write into one entry -- an entry holding half
of each is the other way one bundle gives two answers.

**Two checkouts are the case these processes cannot make.** Both run from the
same `REPO_ROOT`, so a field holding a path agrees between them and the
invariant reads as held. `manifest.json` recorded one -- the file the bundle was
read from -- and this suite was green over it for as long as it existed. So the
absence of a machine's own paths is asserted directly, against the artefact,
rather than left to a comparison that cannot see it.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from collections.abc import Callable
from pathlib import Path

import pytest
from conftest import NOT_EXTRACTED

from idleonwikibot.core.extract.runner import extract_bundle
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.core.store import rederive as module
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.rederive import rederive
from idleonwikibot.core.store.rederived_build import part_builds
from idleonwikibot.core.store.rederived_cache import STAMP, complete
from idleonwikibot.paths import REPO_ROOT, SECTIONS_ROOT

#: The build every derivation here reads, **on both sides of every comparison**.
#:
#: One name in one place: what is asserted is that two runs agree with each
#: other, so the two sides have to be the same build and nothing else can
#: enforce it. Moving it forward is a deliberate edit of this line.
BUILD = "1.20d"

#: Two hash seeds, fixed rather than left to the interpreter. Fixed so a failure
#: reproduces from the same command, and two rather than one because one seed
#: measures nothing: what varies is the order a set yields, and one process has
#: one order however many times it is asked.
SEEDS = ("1", "4")

#: How long a builder waits for the other before giving up and writing anyway,
#: which fails the test rather than hanging it.
_WAIT = 5

#: What `rederive` calls to fill a directory, which these tests stand in for.
Pipeline = Callable[[Archive, VersionEntry, Path, object], None]

#: Every rule of one archived build, hashed, in a process of its own.
RULES = """
import hashlib, json, sys
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.logic.rules import records_of
from idleonwikibot.core.store.archive import Archive

label = sys.argv[1]
archive = Archive()
entry = next(one for one in archive.entries() if one.label == label)
records = records_of(Decipherer(label, archive.read_bundle(entry.sha256)))
text = json.dumps(
    {name: record.to_json() for name, record in records.items()}, sort_keys=True
)
print(len(records), hashlib.sha256(text.encode("utf-8")).hexdigest())
"""

#: The whole pipeline over one archived build, into a named root, every artefact
#: hashed. The root is that run's alone: what is compared here is two
#: derivations, and two writers are the subject of another test.
PIPELINE = """
import hashlib, re, sys
from pathlib import Path
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.rederive import rederive

label, root = sys.argv[1], Path(sys.argv[2])
archive = Archive()
entry = next(one for one in archive.entries() if one.label == label)
rederive(archive, entry, root=root)
for one in Artefact:
    # How long each fact took is the run's own; it is no part of what was derived.
    data = re.sub(rb'"fact_seconds": \\{[^}]*\\}', b"", (root / entry.short_hash / one.filename).read_bytes())
    print(one.filename, hashlib.sha256(data).hexdigest())
"""


def test_a_manifest_records_nothing_about_the_machine_that_wrote_it() -> None:
    # The field that was not pure, asserted where the two-process comparison
    # cannot reach: both of those run from one REPO_ROOT and agree about a path
    # whatever it says. `manifest.json` recorded the file the bundle was read
    # from -- an absolute path -- so the same bundle derived in two checkouts
    # gave two manifests, and this suite was green over it for as long as the
    # field existed. Nothing read it, which is the shape of defect this project
    # keeps finding late rather than a reason it was safe.
    report = extract_bundle(
        BundleSource(data=b"var N = 1;", origin=str(REPO_ROOT / "N.js"), sha256="ab" * 32),
        "test",
        Path(tempfile.mkdtemp()),
    )
    written = json.dumps(report.to_json())
    assert "source" not in report.to_json()
    assert str(REPO_ROOT) not in written
    assert "N.js" not in written
    # The hash is what the archive is addressed by, and it is the whole of what
    # a path was ever standing in for.
    assert report.sha256 == "ab" * 32


def _archived(label: str) -> None:
    """Skip unless the archive holds this build and the bundle it was made from."""
    archive = Archive()
    entry = next((one for one in archive.entries() if one.label == label), None)
    if entry is None:
        pytest.skip(f"{label} is not in the archive")
    if not archive.has_bundle(entry.sha256):
        pytest.skip(f"{label} has no archived bundle, so nothing derives from it")


def _at_seed(program: str, arguments: list[str], seed: str) -> subprocess.Popen[str]:
    """Start one derivation in a process of its own, at a named hash seed."""
    return subprocess.Popen(
        [sys.executable, "-c", program, *arguments],
        cwd=REPO_ROOT,
        env={**os.environ, "PYTHONHASHSEED": seed},
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def _finished(started: list[subprocess.Popen[str]]) -> list[str]:
    """Wait for every process and return what each printed."""
    out: list[str] = []
    for one in started:
        printed, failed = one.communicate()
        assert one.returncode == 0, failed
        out.append(printed.strip())
    return out


@pytest.mark.slow
def test_the_deciphered_rules_are_the_same_in_another_process() -> None:
    # The archive stores deciphered logic as text and a changelog counts
    # differences in that text, so a rule that comes out differently from one
    # run to the next reports as the game having changed it. One rule of 1,497
    # did, for as long as the pass that picks which repeated value to name read
    # its candidates out of a set.
    _archived(BUILD)
    if not (SECTIONS_ROOT / BUILD).is_dir():
        # The annotator's names come from that build's own sections, which are
        # regenerable and are not in every checkout.
        pytest.skip(NOT_EXTRACTED.format(label=BUILD))
    first, second = _finished([_at_seed(RULES, [BUILD], seed) for seed in SEEDS])
    assert first == second, f"seed {SEEDS[0]}: {first}, seed {SEEDS[1]}: {second}"


@pytest.mark.slow
@pytest.mark.archive
def test_a_re_derivation_is_the_same_re_derivation(tmp_path: Path) -> None:
    # All four artefacts, from the archived bundle and pak alone. The rules are
    # where an unordered pass has reached the output twice now, and they are not
    # the only artefact a comparison reads: a capture is manifest, assets, rules
    # and data, and re-derivation promises the lot.
    _archived(BUILD)
    roots = [tmp_path / f"seed-{seed}" for seed in SEEDS]
    try:
        first, second = _finished(
            [
                _at_seed(PIPELINE, [BUILD, str(root)], seed)
                for root, seed in zip(roots, SEEDS, strict=True)
            ]
        )
        assert first == second, f"\n{first}\nagainst\n{second}"
    finally:
        # Two whole pipelines is about 250 MB and pytest keeps the last three
        # runs' temporary directories.
        for root in roots:
            shutil.rmtree(root, ignore_errors=True)


def _archive_with_bundle(tmp_path: Path) -> tuple[Archive, VersionEntry]:
    """An archive holding one bundle, and the entry naming it."""
    archive = Archive(tmp_path / "archive")
    sha = "b" * 64
    archive.store_bundle(sha, b"var N = 1;")
    return archive, VersionEntry(
        sha256=sha, captured="2026-09-07", directory="b", label=BUILD
    )


def _interleaved(paused: threading.Event, resumed: threading.Event) -> Pipeline:
    """Two pipelines writing one directory the way two real runs do.

    ``run-1`` writes two artefacts, is held up, and writes the other two after
    ``run-2`` has written all four. That is what a run being descheduled part
    way through leaves behind, and the only arrangement that produces a mixture:
    both runs writing straight through in the same order would leave whichever
    finished last, which looks exactly like one run's work.
    """

    def build(
        _archive: Archive, _entry: VersionEntry, into: Path, _progress: object
    ) -> None:
        tag = threading.current_thread().name
        into.mkdir(parents=True, exist_ok=True)
        if tag == "run-2":
            paused.wait(_WAIT)
        for at, one in enumerate(Artefact):
            if tag == "run-1" and at == 2:
                paused.set()
                resumed.wait(_WAIT)
            (into / one.filename).write_text(tag, encoding="utf-8")
        if tag == "run-2":
            resumed.set()

    return build


def test_two_builds_of_one_capture_leave_one_builds_work(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The app's run lock is the app's alone: a `changelog` typed in a terminal
    # neither takes it nor is seen by it, so two runs building one capture is
    # the ordinary case. Built into the entry itself, what results is whichever
    # file each run wrote last -- four artefacts, the right counters, and a
    # mixture that `complete` and `stale` both pass.
    archive, entry = _archive_with_bundle(tmp_path)
    root = tmp_path / "cache"
    work = root / entry.short_hash
    monkeypatch.setattr(
        module, "_run_pipeline", _interleaved(threading.Event(), threading.Event())
    )

    seen: list[set[str]] = []
    reading = True

    def watch() -> None:
        while reading:
            try:
                if complete(work):
                    seen.append(
                        {
                            (work / one.filename).read_text(encoding="utf-8")
                            for one in Artefact
                        }
                    )
            except FileNotFoundError:
                # The entry was renamed aside between looking and reading. That
                # is the swap doing its job, not a mixture -- and it is what a
                # real reader sees as "not cached", not as half a capture. It
                # is not a sample of anything, so it is not one.
                pass
            time.sleep(0.005)

    reader = threading.Thread(target=watch, name="reader")
    reader.start()
    # **Both told to rebuild, so neither follows the other.** `rederive` now
    # watches for a build already in flight and waits for it rather than
    # repeating 145 seconds of work, which would make this test pass by never
    # having two builders at all. What is under test here is the swap, for the
    # case following cannot help: two runs that started in the same instant and
    # cannot see each other yet. Following has its own suite.
    builders = [
        threading.Thread(
            target=rederive,
            args=(archive, entry, root),
            kwargs={"rebuild": True},
            name=f"run-{at}",
        )
        for at in (1, 2)
    ]
    for one in builders:
        one.start()
    for one in builders:
        one.join()
    reading = False
    reader.join()

    written = {(work / one.filename).read_text(encoding="utf-8") for one in Artefact}
    assert len(written) == 1, f"the entry holds {written}"
    assert (work / STAMP).is_file()
    # Every time the entry looked whole to a reader, it was one run's work.
    assert all(len(one) == 1 for one in seen), seen
    assert part_builds(root) == []


def test_a_build_that_dies_leaves_nothing_a_reader_takes_for_an_entry(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Why the build happens beside the entry rather than in it. A run that died
    # part way through used to leave a directory under the entry's own name, and
    # the next reader had to tell a half-built capture from a whole one by
    # counting the files in it.
    archive, entry = _archive_with_bundle(tmp_path)
    root = tmp_path / "cache"

    def die(
        _archive: Archive, _entry: VersionEntry, into: Path, _progress: object
    ) -> None:
        into.mkdir(parents=True, exist_ok=True)
        (into / Artefact.MANIFEST.filename).write_text("{}", encoding="utf-8")
        raise KeyboardInterrupt

    monkeypatch.setattr(module, "_run_pipeline", die)
    with pytest.raises(KeyboardInterrupt):
        rederive(archive, entry, root)

    assert not (root / entry.short_hash).exists()
    left = part_builds(root)
    assert len(left) == 1 and "." in left[0].name
