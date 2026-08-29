"""Every directory the code reaches for, derived once and named.

Two roots, and the distinction between them is the point. :data:`PACKAGE_ROOT` is
this package; :data:`REPO_ROOT` is the checkout that contains it. They differ by
one level, and at a call site that difference is invisible -- which is exactly how
a root comes to resolve somewhere plausible and wrong. Before the collapse into
one package (decision 102) twelve modules each spelled out their own
``Path(__file__).resolve().parent.parent / ...``; the same expression now means
two different things depending on where the module sits, so it is written here
instead of by feel.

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

from pathlib import Path

#: The `idleonwikibot` package itself. Anything shipped *as part of the code*
#: hangs off this -- the jinja2 templates, and the model and repository files
#: `tools/port.py` generates.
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

#: The version archive. The one directory in this repository that cannot be
#: rebuilt from anything, and the only copy of the game files it holds.
ARCHIVE_ROOT = REPO_ROOT / "archive"

#: Hand-maintained TOML: anything a human worked out and confirmed. Inside the
#: package, not beside it (decision 115): being hand-edited was the argument for
#: keeping it at the root, and it loses to these being data the package needs in
#: order to run at all, exactly as `templates/` is. `versions.toml` is written by
#: `capture` as well as read, so it was never purely hand-maintained either.
OVERRIDES_DIR = PACKAGE_ROOT / "overrides"

#: Prose, plus the reports the tools write for a human to read.
DOCS_ROOT = REPO_ROOT / "docs"

#: Evidence this project did not produce and cannot produce again: real cloud
#: saves, and answers recorded from a running game. Committed for the same
#: reason :data:`ARCHIVE_ROOT` is, and separate from it because these are not
#: the game's own files -- losing them would cost evidence rather than the
#: ability to compare builds. See `outside_data/README.md` for what each set can
#: and cannot prove, which is the part that gets forgotten.
OUTSIDE_DATA = REPO_ROOT / "outside_data"

#: Four cloud saves of one account, five months apart (Task 35).
SAVES_ROOT = OUTSIDE_DATA / "saves"

#: 431 answers the running game gave to calls on its own functions.
ORACLE_ROOT = OUTSIDE_DATA / "oracle"

# The *game's* patch notes have no root of their own. `update` writes one page
# per build to `EXPORTED_ROOT / <label> / "changelog.md"`, beside that build's
# repo, list, ts and logic output, so everything one capture produced sits in one
# directory. They were committed at `docs/changelog/` until decision 115; they
# are output like the rest of this tree now, and the comparison can be run again
# from the archive whenever a page is wanted back.
#
# Not `RELEASES.md`, which is this project's own history -- two things called
# changelog in one repository is a trap every future reader walks into once.

#: Unreleased change fragments, one per task, which `release` folds into
#: `RELEASES.md` on `main` after a merge. Under `.claude/` because a task worker
#: writes them and nothing else reads them (decision 115).
CHANGES_ROOT = REPO_ROOT / ".claude" / "changes"

#: jinja2 templates. Part of the code, so inside the package.
TEMPLATES_ROOT = PACKAGE_ROOT / "templates"
