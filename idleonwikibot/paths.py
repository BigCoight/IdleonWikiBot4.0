"""Every directory the code reaches for, derived once and named.

Two roots, and the distinction between them is the point. :data:`PACKAGE_ROOT` is
this package; :data:`REPO_ROOT` is the checkout that contains it. They differ by
one level, and at a call site that difference is invisible -- which is exactly how
a root comes to resolve somewhere plausible and wrong.
``Path(__file__).resolve().parent.parent / ...`` means two different things
depending on how deep the module sits, so every root is written here once instead
of spelled out by feel in twelve places.

The second distinction is the one the layout exists to teach.
:data:`GENERATED_ROOT` can be deleted at any moment and rebuilt from the installed
game with two commands. :data:`ARCHIVE_ROOT` cannot be rebuilt from anything --
Steam overwrites the bundle in place, so an old build cannot be fetched again --
and it is deliberately *not* a child of the generated tree.

There is one generated folder, the main checkout's (:data:`SHARED_GENERATED_ROOT`).
A worktree has none of its own: it writes what it rebuilds into its overlay,
``generated/branches/<branch>/`` inside the shared folder, and reads through
:func:`reading`, which takes the overlay's copy of a path when it holds one and
the shared copy otherwise. Nothing links to anything, so removing a worktree
cannot reach the shared folder.

These are defaults, not constants the code reaches for mid-run. A command is
handed ``args.sections_root`` and passes it down; a run pointed at another
directory stays pointed there all the way through.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from pathlib import Path

#: Names a directory to use as :data:`OLD_ARCHIVE_ROOT` instead of the main
#: checkout's `archive-old/`.
OLD_ARCHIVE_VAR = "IDLEON_OLD_ARCHIVE"


def main_checkout(checkout: Path) -> Path:
    """The main checkout that `checkout` belongs to: itself unless it is a worktree.

    A worktree's ``.git`` is a file, ``gitdir: <main>/.git/worktrees/<name>``,
    and that directory's ``commondir`` names the shared ``.git``, whose parent
    is the main checkout. Read in plain Python: no subprocess, no git on the
    path. A ``.git`` file with no ``commondir`` beside its target belongs to a
    repository with its own git directory, which is then its own main checkout.

    Raises:
        ValueError: If ``.git`` is a file that does not say ``gitdir:``. Git
            writes nothing else there, so the checkout is broken rather than
            unusual, and guessing would point the shared archive somewhere wrong.
    """
    marker = checkout / ".git"
    if not marker.is_file():
        return checkout
    text = marker.read_text(encoding="utf-8").strip()
    prefix = "gitdir:"
    if not text.startswith(prefix):
        raise ValueError(f"{marker} is a file but does not name a gitdir: {text[:80]!r}")
    gitdir = checkout / text.removeprefix(prefix).strip()
    common = gitdir / "commondir"
    if not common.is_file():
        return checkout
    return (gitdir / common.read_text(encoding="utf-8").strip()).resolve().parent


def old_archive_root(
    checkout: Path, environ: Mapping[str, str] = os.environ
) -> Path:
    """Where `archive-old/` is for code running in `checkout`.

    :data:`OLD_ARCHIVE_VAR` when it is set; otherwise the main checkout's
    `archive-old/`, the same directory from every worktree. Never one inside a
    worktree: `archive-old/` is ignored, and removing a worktree deletes its
    ignored files without asking.
    """
    named = environ.get(OLD_ARCHIVE_VAR)
    if named:
        return Path(named)
    return main_checkout(checkout) / "archive-old"


#: Names a directory to use as the generated folder instead of the main
#: checkout's `generated/`. A run pointed there writes there too: it has no overlay.
GENERATED_VAR = "IDLEON_GENERATED"

#: The generated folder's name in a checkout. Spelled here only: a path into
#: generated output is built from a root below, never from this name.
GENERATED_FOLDER = "generated"

#: The folder under the shared generated folder that holds each branch's overlay.
BRANCHES = "branches"


def shared_generated_root(checkout: Path, environ: Mapping[str, str] = os.environ) -> Path:
    """The one generated folder: :data:`GENERATED_VAR` when set, else the main checkout's `generated/`."""
    named = environ.get(GENERATED_VAR)
    if named:
        return Path(named)
    return main_checkout(checkout) / GENERATED_FOLDER


def branch_of(checkout: Path) -> str | None:
    """The branch a worktree has checked out, or None for the main checkout.

    A detached worktree is named by its folder, so its writes still have an
    overlay of their own. A ``/`` in a branch name becomes ``-``: the overlay is
    one folder, removed by that one name.
    """
    if main_checkout(checkout) == checkout:
        return None
    gitdir = checkout / (checkout / ".git").read_text(encoding="utf-8").strip().removeprefix("gitdir:").strip()
    head = (gitdir / "HEAD").read_text(encoding="utf-8").strip()
    prefix = "ref: refs/heads/"
    name = head.removeprefix(prefix) if head.startswith(prefix) else checkout.name
    return name.replace("/", "-")


def overlay_root(checkout: Path, environ: Mapping[str, str] = os.environ) -> Path | None:
    """The overlay code running in `checkout` writes to: its branch's, None on the main checkout or under :data:`GENERATED_VAR`."""
    branch = branch_of(checkout)
    if branch is None or environ.get(GENERATED_VAR):
        return None
    return shared_generated_root(checkout, environ) / BRANCHES / branch


def generated_of(checkout: Path, environ: Mapping[str, str] = os.environ) -> Path:
    """Where code running in `checkout` writes generated files: its overlay, else the shared folder."""
    return overlay_root(checkout, environ) or shared_generated_root(checkout, environ)


#: The `idleonwikibot` package itself. Anything shipped *as part of the code*
#: hangs off this -- the jinja2 templates, and the model and repository files
#: `core/tools/port/port.py` generates.
#:
#: This module stays loose at the top of the package rather than moving under
#: `core/` with the rest of the machinery, and that is the whole of decision
#: 103 restated: this file exists because `parent.parent` meant two different
#: things depending on a module's depth. Giving the module that settles depth a
#: depth of its own is the mistake it was written to end.
PACKAGE_ROOT = Path(__file__).resolve().parent

#: The checkout. Everything a human maintains or the tools write for one --
#: `docs/`, `RELEASES.md`, and the archive -- hangs off this.
REPO_ROOT = PACKAGE_ROOT.parent

#: The main checkout. :data:`REPO_ROOT` itself, unless the code runs from a
#: worktree.
MAIN_CHECKOUT = main_checkout(REPO_ROOT)

#: The one generated folder, read in place from every checkout. Regenerable, and
#: freely deletable: two commands rebuild all of it from the installed game.
SHARED_GENERATED_ROOT = shared_generated_root(REPO_ROOT)

#: This branch's overlay inside :data:`SHARED_GENERATED_ROOT`; None on the main checkout.
OVERLAY_ROOT = overlay_root(REPO_ROOT)

#: Where this checkout writes what it rebuilds: the shared folder on the main
#: checkout, the branch's overlay in a worktree. Read through :func:`reading`.
GENERATED_ROOT = generated_of(REPO_ROOT)

#: One subdirectory of extracted JSON per version, written by `extract`.
SECTIONS_ROOT = GENERATED_ROOT / "sections"

#: One subdirectory of exported JSON, TypeScript and rewritten logic per version.
EXPORTED_ROOT = GENERATED_ROOT / "exported"

#: The newest build's export, tracked by git: always this checkout's own copy, so
#: a branch's rebuild shows in the branch's diff and reaches main only by merge.
LATEST_ROOT = REPO_ROOT / GENERATED_FOLDER / "exported" / "latest"

#: Unpacked pictures, re-derived captures and other caches keyed by what made
#: them. Shared by every checkout: one key is the same bytes whichever branch
#: built it. A cache not keyed that way sits under :data:`GENERATED_ROOT`.
CACHE_ROOT = SHARED_GENERATED_ROOT / "cache"

#: Every command the app has run: command line, exit code, when, how long. A
#: terminal has scrollback; an app that puts these actions one click away has
#: nothing unless it keeps a record. Regenerable output in the sense that losing
#: it costs nothing but the history, which is why it sits here rather than in the
#: archive.
RUN_LOG = SHARED_GENERATED_ROOT / "runs.jsonl"

#: Each job's full output, one file per job; the newest hundred are kept.
JOB_LOGS = SHARED_GENERATED_ROOT / "jobs"

#: The version archive. The one directory in this repository that cannot be
#: rebuilt from anything, and the only copy of the game files it holds.
ARCHIVE_ROOT = REPO_ROOT / "archive"

#: Builds published before the renumbering of 6 November 2025: the maintainer's
#: local copy, gitignored and read by no test. An archive of its own, with its
#: own index and label table beside it.
#:
#: Shared between checkouts like the generated folder: a worktree reads the main
#: checkout's copy in place, and nothing links to it or copies it.
OLD_ARCHIVE_ROOT = old_archive_root(REPO_ROOT)

#: What the game's server said, dated, and the host's ``firebase.js`` that
#: reads it. A sibling of :data:`ARCHIVE_ROOT` and not a child: it is game
#: information that cannot be read again once the server has moved on, but it is
#: not a build, and everything that lists the archive lists builds.
SERVER_ARCHIVE_ROOT = REPO_ROOT / "archive-server"

#: Hand-maintained TOML: anything a human worked out and confirmed. Inside the
#: package, not beside it: being hand-edited is an argument for keeping it at
#: the root, and it loses to these being data the package needs in order to run
#: at all, exactly as `templates/` is. `versions.toml` is written by
#: `capture` as well as read, so it was never purely hand-maintained either.
OVERRIDES_DIR = PACKAGE_ROOT / "overrides"

#: The manual: how to use this and how it works. Three hand-written pages and
#: `commands.md`, which `commands --write` regenerates off the parser.
#:
#: The reports the tools write are deliberately *not* here -- see
#: :data:`REPORTS_ROOT`. `docs/steam-manifests.md` is, and is the exception that
#: shows the rule: a person pastes Steam console output into it and `sweep`
#: reads it back, so it is an input a human maintains, not a generated one.
DOCS_ROOT = REPO_ROOT / "docs"

#: What the tools write for a human to read: a ranked proposal with its
#: evidence, never a binding. Inside the package rather than in
#: `docs/`, because `docs/` is the manual and none of these are that -- a reader
#: who wants to *use* the tool never opens one. `reports/README.md` says which
#: tool writes which file, and that they are never hand-edited.
REPORTS_ROOT = PACKAGE_ROOT / "reports"

#: Evidence this project did not produce and cannot produce again: real cloud
#: saves, and answers recorded from a running game. Committed for the same
#: reason :data:`ARCHIVE_ROOT` is, and separate from it because these are not
#: the game's own files -- losing them would cost evidence rather than the
#: ability to compare builds. See `tests/fixtures/outside_data/README.md` for what each set can
#: and cannot prove, which is the part that gets forgotten.
OUTSIDE_DATA = REPO_ROOT / "tests" / "fixtures" / "outside_data"

#: Four cloud saves of one account, five months apart.
SAVES_ROOT = OUTSIDE_DATA / "saves"

#: 431 answers the running game gave to calls on its own functions.
ORACLE_ROOT = OUTSIDE_DATA / "oracle"

# The *game's* patch notes have no root of their own. `update` writes one page
# per build to `EXPORTED_ROOT / <label> / "changelog.md"`, beside that build's
# repo, list, ts and logic output, so everything one capture produced sits in one
# directory. They are output like the rest of this tree rather than committed
# documentation, and the comparison can be run again from the archive whenever a
# page is wanted back.
#
# Not `RELEASES.md`, which is this project's own history -- two things called
# changelog in one repository is a trap every future reader walks into once.

#: Unreleased change fragments, one per task, which `release` folds into
#: `RELEASES.md` on `main` after a merge. Under `.claude/` because a task worker
#: writes them and nothing else reads them.
CHANGES_ROOT = REPO_ROOT / ".claude" / "changes"

#: jinja2 templates. Part of the code, so inside the package -- and inside the
#: one package that renders them, because the app is the only thing with
#: templates. A second consumer would move them back up; one does not.
TEMPLATES_ROOT = PACKAGE_ROOT / "core" / "app" / "templates"


def reading(path: Path, overlay: Path | None = None, shared: Path | None = None) -> Path:
    """Where to read `path` from: the overlay's copy when it holds one, else the shared folder's.

    A path outside the overlay (the main checkout, a folder a command was
    pointed at, a test's temporary tree) is returned as it is. Writes need no
    resolver: a path under :data:`GENERATED_ROOT` already lands in the overlay.
    `overlay` and `shared` default to this checkout's.
    """
    top = OVERLAY_ROOT if overlay is None else overlay
    if top is None or path.exists() or not path.is_relative_to(top):
        return path
    return (SHARED_GENERATED_ROOT if shared is None else shared) / path.relative_to(top)


def layers(path: Path, overlay: Path | None = None, shared: Path | None = None) -> list[Path]:
    """The copies of `path` a reader sees, the shared folder's first and the overlay's last, so a copy laid over in order is what :func:`reading` reads."""
    top = OVERLAY_ROOT if overlay is None else overlay
    if top is None or not path.is_relative_to(top):
        return [path] if path.exists() else []
    beneath = (SHARED_GENERATED_ROOT if shared is None else shared) / path.relative_to(top)
    return [one for one in (beneath, path) if one.exists()]


def listing(directory: Path, overlay: Path | None = None, shared: Path | None = None) -> list[Path]:
    """`directory`'s children as a reader sees them: the overlay's, then the shared ones it does not shadow by name.

    Sorted by name within each part; a path outside the overlay lists as itself.
    """
    top = OVERLAY_ROOT if overlay is None else overlay
    own = sorted(directory.iterdir()) if directory.is_dir() else []
    if top is None or not directory.is_relative_to(top):
        return own
    beneath = (SHARED_GENERATED_ROOT if shared is None else shared) / directory.relative_to(top)
    if not beneath.is_dir():
        return own
    names = {one.name for one in own}
    return own + sorted(one for one in beneath.iterdir() if one.name not in names)
