"""Assign a version number, on `main`, after a merge.

A worker never picks a number. It writes a fragment to ``changes/`` declaring a
**level** -- ``minor`` for a new capability, ``patch`` for a fix or a refactor --
and the number is assigned here.

That is collision-proof by construction rather than by locking. Work happens on
parallel branches, but merging into ``main`` is a queue of one, so version
assignment sits at the only point in the workflow that is already serialised.
Reserving a number up front fails instead: merge order is not work order, and an
abandoned branch would burn a number forever. Merging into ``main`` is a queue
of one, so assigning at merge cannot collide and reserving up front can.

One file per task, so git never has to merge anything. Distinct filenames merge
cleanly every time; a worker that edits ``RELEASES.md`` from a branch reintroduces
exactly the conflict this avoids.

The **format version** is a second, independent counter. It answers the one
question a commit hash cannot: did the *shape* of the exported data change. Most
commits do not touch a model, so a commit hash would raise a false alarm nearly
every time; a format version raises one only when a comparison across it would
report this project's own models as the game's.
"""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from idleonwikibot import paths

ROOT = paths.REPO_ROOT

#: Where the unreleased fragments wait.
CHANGES = paths.CHANGES_ROOT

#: The release history. Written here and nowhere else.
RELEASES = ROOT / "RELEASES.md"

#: Both counters live here, under ``[tool]`` -- a ``[project]`` table would
#: declare this installable, which its own first line says it is not.
PYPROJECT = ROOT / "pyproject.toml"

#: Not a fragment. The format guide lives beside the fragments it describes.
NOT_A_FRAGMENT = "README.md"

#: The levels, weakest first. The highest across every fragment wins.
LEVELS = ("patch", "minor")

_VERSION_LINE = re.compile(r'^(version\s*=\s*)"(\d+)\.(\d+)\.(\d+)"\s*$')
_FORMAT_LINE = re.compile(r"^(format_version\s*=\s*)(\d+)\s*$")
_RENDERER_LINE = re.compile(r"^(renderer_version\s*=\s*)(\d+)\s*$")

#: The first release heading in ``RELEASES.md``. A new entry goes above it.
_FIRST_ENTRY = re.compile(r"^## \d", re.MULTILINE)


class ReleaseError(Exception):
    """A release cannot be made as things stand."""


@dataclass(frozen=True, slots=True)
class Fragment:
    """One task's declaration of what it did and how much it moved."""

    path: Path
    task: str
    bump: str
    format_changed: bool
    #: True when this task changed how a deciphered rule is *written* -- a
    #: rewrite rule, a layout change, a new annotation. Separate from
    #: :attr:`format_changed` because the two are genuinely independent: a
    #: rewrite rule alters no exported key, so a task that changes every rule's
    #: text ships `format: false` and nothing downstream would notice.
    renderer_changed: bool
    bullets: list[str]

    @property
    def name(self) -> str:
        return self.path.stem


@dataclass
class ReleaseResult:
    """What `release` assigned and wrote."""

    #: The number just assigned.
    version: str
    previous: str
    #: The shape counter, bumped only when the exported data's keys change. Two
    #: captures with different values cannot be honestly compared until the older
    #: one is re-derived.
    format_version: int
    previous_format: int
    #: The renderer counter, bumped only when the deciphered logic's text
    #: changes for reasons that are this project's. Two captures with different
    #: values
    #: cannot have their rules compared until the older one is re-derived.
    renderer_version: int
    previous_renderer: int
    #: The fragments folded into this release, in the order they are written out.
    fragments: list[Fragment] = field(default_factory=list)
    #: The commit this made, or ``None`` when ``--no-commit`` was passed.
    committed: str | None = None

    @property
    def format_bumped(self) -> bool:
        return self.format_version != self.previous_format

    @property
    def renderer_bumped(self) -> bool:
        return self.renderer_version != self.previous_renderer

    def render(self) -> str:
        lines = [f"released {self.previous} -> {self.version}"]
        if self.format_bumped:
            lines.append(
                f"  format version {self.previous_format} -> {self.format_version}"
                f"  -- captures either side of this cannot be compared without "
                f"re-deriving"
            )
        if self.renderer_bumped:
            lines.append(
                f"  renderer version {self.previous_renderer} -> "
                f"{self.renderer_version}"
                f"  -- a changelog spanning this re-derives both sides rather "
                f"than reporting our own rewriting as the game's"
            )
        for fragment in self.fragments:
            lines.append(f"  consumed {fragment.name}  ({fragment.bump})")
        lines.append(f"  {RELEASES.name} updated")
        if self.committed:
            lines.append(f"  committed {self.committed}")
        return "\n".join(lines)


def read_versions(pyproject: Path = PYPROJECT) -> tuple[str, int, int]:
    """The release, format and renderer versions ``pyproject.toml`` holds.

    Read line by line rather than through ``tomllib`` because the same lines are
    rewritten in place a moment later, and a parse-then-serialise round trip
    would discard the comments that explain what the counters are for.

    The two counters answer different questions and neither substitutes for the
    other. ``format_version`` is the shape of the exported data -- which keys a
    row has. ``renderer_version`` is the spelling of the deciphered logic --
    which characters a rule is written with. A rewrite rule changes the second
    and not the first, so a capture can be rendered by different code while its
    exported shape is identical.

    Raises:
        ReleaseError: If any of the three is absent. Inventing a starting value
            is worse than stopping -- it would silently restart the history, or
            claim two captures were rendered alike when nobody knows.
    """
    version: str | None = None
    format_version: int | None = None
    renderer: int | None = None
    for line in pyproject.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if (match := _VERSION_LINE.match(stripped)) is not None:
            version = f"{match.group(2)}.{match.group(3)}.{match.group(4)}"
        elif (formatted := _FORMAT_LINE.match(stripped)) is not None:
            format_version = int(formatted.group(2))
        elif (rendered := _RENDERER_LINE.match(stripped)) is not None:
            renderer = int(rendered.group(2))
    if version is None or format_version is None or renderer is None:
        raise ReleaseError(
            f"{pyproject} does not hold a version, a format_version and a "
            f"renderer_version under [tool.idleonwikibot]."
        )
    return version, format_version, renderer


def format_version(pyproject: Path = PYPROJECT) -> int:
    """Which shape of exported data this code writes. Stamped into every capture."""
    return read_versions(pyproject)[1]


def renderer_version(pyproject: Path = PYPROJECT) -> int:
    """Which spelling of the deciphered logic this code writes.

    Stamped into every capture, and the thing a changelog checks before it
    reports a count of changed rules. A capture rendered by different code has
    to be re-derived before its rules can be compared, because the archive
    stores the rendered text rather than a shape.
    """
    return read_versions(pyproject)[2]


def read_fragment(path: Path) -> Fragment:
    """Parse one ``changes/<NN>-<slug>.md``.

    The front matter is read as plain ``key: value`` lines rather than as YAML,
    because it has three keys and adding a dependency to parse them would be the
    tail wagging the dog.

    Raises:
        ReleaseError: If the front matter is missing or declares a level that is
            not one of the two. A fragment that cannot be read is a task whose
            release level nobody knows, and guessing it is how a capability
            release gets filed as a patch.
    """
    text = path.read_text(encoding="utf-8")
    parts = text.split("---")
    if len(parts) < 3 or parts[0].strip():
        raise ReleaseError(
            f"{path.name} has no front matter. It must open with a --- fenced "
            f"block declaring task, bump and format. See {CHANGES.name}/README.md."
        )
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.split("#")[0].strip()

    bump = meta.get("bump", "")
    if bump not in LEVELS:
        raise ReleaseError(
            f"{path.name} declares bump {bump!r}. It must be one of: "
            f"{', '.join(LEVELS)}."
        )
    bullets = _bullets("---".join(parts[2:]))
    if not bullets:
        raise ReleaseError(
            f"{path.name} lists no changes. A release entry with no body says "
            f"nothing to whoever reads it in six months."
        )
    return Fragment(
        path=path,
        task=meta.get("task", path.stem),
        bump=bump,
        format_changed=meta.get("format", "false").lower() == "true",
        renderer_changed=meta.get("renderer", "false").lower() == "true",
        bullets=bullets,
    )


def _bullets(body: str) -> list[str]:
    """The fragment's list items, each with the lines that continue it.

    A bullet keeps its continuation lines. Taking only lines that *start* with a
    dash truncated every bullet to its first line, which turned a release entry
    into a column of half-sentences -- and the whole point of a fragment is that
    somebody reads it in six months.

    A paragraph after a blank line is not a bullet and does not reach
    ``RELEASES.md``. That is where a fragment puts its workings -- how a `format`
    flag was measured, say -- which belong to whoever reviews the branch rather
    than to the release notes.
    """
    bullets: list[str] = []
    listing = False
    for line in body.splitlines():
        if line.strip().startswith(("-", "*")):
            bullets.append(line.rstrip())
            listing = True
        elif not line.strip():
            # A blank line ends the list. Prose appended to the last bullet would
            # read as part of it.
            listing = False
        elif listing and bullets:
            bullets[-1] += f"\n{line.rstrip()}"
    return bullets


def fragments(changes: Path = CHANGES) -> list[Fragment]:
    """Every unreleased fragment, in filename order."""
    if not changes.is_dir():
        return []
    return [
        read_fragment(path)
        for path in sorted(changes.glob("*.md"))
        if path.name != NOT_A_FRAGMENT
    ]


def next_version(current: str, level: str) -> str:
    """The version a given level takes ``current`` to.

    Major stays at 4. It is the rewrite generation, not a semver slot, and
    burning it on the first format change would throw away the identity the
    project is named for.
    """
    major, minor, patch = (int(part) for part in current.split("."))
    if level == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def dirty(root: Path = ROOT) -> list[str]:
    """Anything git would not carry into the release commit."""
    result = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    )
    return [line for line in result.stdout.splitlines() if line.strip()]


@dataclass(frozen=True, slots=True)
class _Restore:
    """One file a release changed, and the bytes it held before.

    Bytes rather than text: putting a file back has to put it back exactly, and
    a read-then-write through text mode rewrites the line endings on the way.
    """

    path: Path
    before: bytes

    def undo(self) -> None:
        self.path.write_bytes(self.before)


@dataclass(frozen=True, slots=True)
class _Applied:
    """What a release has changed so far, and what it takes to unchange it.

    Holds enough to put the tree back exactly as it was, and enough to know when
    it must not: :attr:`head` is the commit the repository stood on before
    anything was written.
    """

    #: Every file the release writes, read before the first one is written.
    written: tuple[_Restore, ...]
    #: The commit ``root`` stood on, or empty when git cannot say.
    head: str
    #: Whether a commit is being attempted. With no commit there is no index to
    #: clear, and ``root`` need not be a repository at all.
    committing: bool

    def names(self) -> str:
        """The files this would put back, in the order they are written."""
        return ", ".join(one.path.name for one in self.written)

    def undo(self, root: Path) -> str:
        """Put every file back, clear the index, and say what that came to.

        **Refuses to undo anything once the commit has been made.** Every way
        git can refuse a commit leaves HEAD where it was, because it writes the
        object and moves the ref last -- so a moved HEAD means the release is
        recorded, and restoring the files would throw it away.

        A restore that cannot finish says so rather than reporting a clean undo.
        A held ``index.lock`` stops the reset while the files go back fine, and a
        tree half returned is the state this exists to prevent.
        """
        if self.committing and (now := _head(root)) != self.head:
            return (
                f"The commit was made before the failure, so nothing was undone: "
                f"{now[:7]} stands and holds {self.names()}. Check that it reads "
                f"as a release commit should."
            )
        stopped: list[str] = []
        for one in self.written:
            try:
                one.undo()
            except OSError as error:
                stopped.append(f"{one.path.name} could not be put back: {error}")
        if self.committing:
            reset = subprocess.run(["git", "reset", "-q"], cwd=root, capture_output=True)
            if reset.returncode:
                stopped.append(
                    "the index could not be reset: "
                    + reset.stderr.decode("utf-8", "replace").strip()
                )
        if stopped:
            return (
                f"Part of it is still applied and has to be sorted out by hand "
                f"before releasing again: {'; '.join(stopped)}."
            )
        return f"Nothing was left applied: {self.names()} are as they were."


def release(
    root: Path = ROOT,
    changes: Path = CHANGES,
    releases: Path = RELEASES,
    pyproject: Path = PYPROJECT,
    commit: bool = True,
    today: date | None = None,
) -> ReleaseResult:
    """Consume every fragment, assign the number, and write the history.

    Long because a release is a sequence that must not be half-done, and the
    order is the specification: read the fragments, decide the level, bump,
    write the history, delete what was consumed, commit. A reader checking
    whether a failure could leave a number assigned but unrecorded is reading
    for the order, and it has to be in one place.

    **All of it applies or none of it does.** Every file is read before the
    first one is written, and anything that fails between there and the commit
    puts all of them back and clears the index -- so what a failed release
    leaves behind is a tree the same command can simply be run on again. The
    exception is a commit that was made before the failure, which is reported
    and left alone.

    Args:
        root: The repository, for the cleanliness check and the commit.
        changes: Where the fragments are.
        releases: The history file to prepend to.
        pyproject: Where both counters live.
        commit: Make the release its own commit. Off for tests.
        today: The date to stamp. Defaults to today's.

    Raises:
        ReleaseError: If the tree is dirty, if there are no fragments, or if any
            of the writes or the commit fails. The first two mean something went
            wrong upstream, and inventing a release is worse than stopping: a
            dirty tree means work that is not in the release is about to be
            described by it, and no fragments means nothing merged. The third
            says what it rolled back, so that what a failure leaves is a state
            rather than a puzzle.
    """
    if commit and (unclean := dirty(root)):
        raise ReleaseError(
            "The working tree is not clean, so a release would describe work that "
            "is not in it. Commit or stash first:\n    "
            + "\n    ".join(unclean[:10])
        )
    found = fragments(changes)
    if not found:
        raise ReleaseError(
            f"No fragments in {changes}, so there is nothing to release. A task "
            f"writes one as part of its own commit -- see {changes.name}/README.md."
        )

    current, current_format, current_renderer = read_versions(pyproject)
    level = max((f.bump for f in found), key=LEVELS.index)
    version = next_version(current, level)
    new_format = current_format + 1 if any(f.format_changed for f in found) else (
        current_format
    )
    new_renderer = current_renderer + 1 if any(
        f.renderer_changed for f in found
    ) else current_renderer

    applied = _Applied(
        written=tuple(
            _Restore(path, path.read_bytes())
            for path in (pyproject, releases, *(one.path for one in found))
        ),
        head=_head(root) if commit else "",
        committing=commit,
    )
    try:
        _write_versions(pyproject, version, new_format, new_renderer)
        _prepend(
            releases, version, new_format, current_format, found, today or date.today()
        )
        for fragment in found:
            fragment.path.unlink()

        result = ReleaseResult(
            version=version,
            previous=current,
            format_version=new_format,
            previous_format=current_format,
            renderer_version=new_renderer,
            previous_renderer=current_renderer,
            fragments=found,
        )
        if commit:
            result.committed = _commit(root, result)
    except (OSError, ReleaseError) as error:
        raise ReleaseError(
            f"The release {current} -> {version} did not go through. {error}\n"
            f"{applied.undo(root)}"
        ) from error
    return result


def _write_versions(
    pyproject: Path, version: str, format_version: int, renderer_version: int
) -> None:
    """Rewrite the three counter lines and nothing else."""
    lines = pyproject.read_text(encoding="utf-8").splitlines(keepends=True)
    for index, line in enumerate(lines):
        ending = "\n" if line.endswith("\n") else ""
        if (match := _VERSION_LINE.match(line.strip())) is not None:
            lines[index] = f'{match.group(1)}"{version}"{ending}'
        elif _FORMAT_LINE.match(line.strip()) is not None:
            lines[index] = f"format_version = {format_version}{ending}"
        elif _RENDERER_LINE.match(line.strip()) is not None:
            lines[index] = f"renderer_version = {renderer_version}{ending}"
    pyproject.write_text("".join(lines), encoding="utf-8")


def _prepend(
    releases: Path,
    version: str,
    format_version: int,
    previous_format: int,
    found: list[Fragment],
    when: date,
) -> None:
    """Put the new entry above the most recent one, rewriting nothing below it."""
    entry = [f"## {version} — {when.isoformat()}", ""]
    if format_version != previous_format:
        entry.append(
            f"**Format version {previous_format} → {format_version}.** The shape of "
            f"the exported data changed, so a comparison spanning this release "
            f"reports our own models as the game's until the older capture is "
            f"re-derived."
        )
        entry.append("")
    for fragment in found:
        entry.extend(fragment.bullets)
    entry.extend(["", ""])

    text = releases.read_text(encoding="utf-8")
    match = _FIRST_ENTRY.search(text)
    at = match.start() if match else len(text)
    releases.write_text(text[:at] + "\n".join(entry) + text[at:], encoding="utf-8")


def _head(root: Path) -> str:
    """The commit ``root`` is on, or an empty string when git cannot say.

    Empty covers a repository with no commits and a git that will not run. Both
    mean the same thing to a rollback -- nothing has been recorded, so putting
    the files back cannot throw anything away.
    """
    try:
        found = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True
        )
    except OSError:
        return ""
    return found.stdout.strip() if found.returncode == 0 else ""


def _git(root: Path, *args: str, stdin: bytes | None = None) -> str:
    """Run one git command, or raise with what git said about refusing it.

    Raises:
        ReleaseError: On any non-zero exit, and on a process that will not
            start. Both are the same thing to a caller -- the command did not
            happen -- and only the message differs.
    """
    try:
        done = subprocess.run(["git", *args], cwd=root, input=stdin, capture_output=True)
    except OSError as error:
        raise ReleaseError(f"git {' '.join(args)} would not run: {error}") from error
    if done.returncode:
        said = done.stderr.decode("utf-8", "replace").strip() or "nothing"
        raise ReleaseError(f"git {' '.join(args)} failed, saying: {said}")
    return done.stdout.decode("utf-8", "replace")


def _commit(root: Path, result: ReleaseResult) -> str:
    """Commit the release as its own commit, and return its short hash.

    **The message goes in on stdin, never in an argument.** Windows refuses to
    start a process whose command line runs past 32,767 characters, and a
    release entry passes that on its own -- one built from 733 fragment lines
    came to 42,774 -- so a release would write all three of its files and then
    fail to record any of them. Handed over this way the message has no length
    limit at all.

    Encoded UTF-8 here rather than passed as text, which would be encoded with
    whatever the machine's locale happens to be. Bullets carry arrows and em
    dashes, ``cp1252`` has no character for an arrow, and git reads a message as
    UTF-8.

    Raises:
        ReleaseError: If git refuses any of the three steps, quoting what it
            said.
    """
    subject = f"Release {result.version}"
    body = "\n".join(
        f"- {bullet.lstrip('-* ').rstrip()}"
        for fragment in result.fragments
        for bullet in fragment.bullets
    )
    if result.format_bumped:
        body += (
            f"\n\nFormat version {result.previous_format} -> {result.format_version}."
        )
    _git(root, "add", "-A")
    _git(root, "commit", "-F", "-", stdin=f"{subject}\n\n{body}".encode())
    return _git(root, "rev-parse", "--short", "HEAD").strip()
