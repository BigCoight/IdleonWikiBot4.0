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
and it is deliberately *not* a child of the generated tree (decisions 50 and 102).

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

#: Regenerable, and freely deletable. Two commands rebuild all of it from the
#: installed game. Grouped under one parent so that fact is visible from `ls`.
GENERATED_ROOT = REPO_ROOT / "generated"

#: One subdirectory of extracted JSON per version, written by `extract`.
SECTIONS_ROOT = GENERATED_ROOT / "sections"

#: One subdirectory of exported JSON, TypeScript and rewritten logic per version.
EXPORTED_ROOT = GENERATED_ROOT / "exported"

#: Unpacked pictures and re-derived captures. Derived from the archive, never the
#: other way round, which is why it lives out here rather than inside it.
CACHE_ROOT = GENERATED_ROOT / "cache"

#: Every command the app has run: command line, exit code, when, how long. A
#: terminal has scrollback; an app that puts these actions one click away has
#: nothing unless it keeps a record. Regenerable output in the sense that losing
#: it costs nothing but the history, which is why it sits here rather than in the
#: archive.
RUN_LOG = GENERATED_ROOT / "runs.jsonl"

#: Each job's full output, one file per job; the newest hundred are kept.
JOB_LOGS = GENERATED_ROOT / "jobs"

#: The version archive. The one directory in this repository that cannot be
#: rebuilt from anything, and the only copy of the game files it holds.
ARCHIVE_ROOT = REPO_ROOT / "archive"

#: The main checkout. :data:`REPO_ROOT` itself, unless the code runs from a
#: worktree.
MAIN_CHECKOUT = main_checkout(REPO_ROOT)

#: Builds published before the renumbering of 6 November 2025: the maintainer's
#: local copy, gitignored and read by no test. An archive of its own, with its
#: own index and label table beside it.
#:
#: The one root shared between checkouts: a worktree reads the main checkout's
#: copy in place, and nothing links to it or copies it. Every other root here
#: stays with its own checkout, so one branch's code never overwrites another's
#: output.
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
