"""Keeping ``exported/latest/`` the newest capture, so git holds one diff of it.

``generated/`` is regenerable and ignored, with one exception: ``latest/`` is
committed. One capture's data lives there under a fixed name, so ``git diff`` on
it is exactly what a patch changed and history holds every previous state without
a directory per build. JSON and TypeScript delta well between builds.

**It is refreshed by a command, never by copying.** `update` does it as a step
of the capture; ``export --latest`` does it after an export of a build already
captured (a merge that changed a repository or a fact). A folder whose freshness
is somebody's habit is stale by the next capture.

Four rules, and each one is a thing that goes wrong otherwise:

* **A real copy. Not a junction, not a symlink.** Tools delete through a link:
  a junction into ``archive/`` followed by ``git worktree remove --force``
  deleted seven captures, both archived bundles and both paks through it.
  Nothing in this repository links to anything, ever.
* **Replace, do not merge.** A file the last capture had and this one does not
  must disappear, or the folder becomes the union of every build that has ever
  been captured and its diff stops meaning anything.
* **Leave ``images/`` out.** 15,000 PNGs that delta badly and rebuild from the
  archived pak on demand. ``.gitignore`` already excludes them, so writing them
  here would be silent waste rather than an error.

  The pattern matches a directory of that name at any depth, so it also catches
  ``new/images/`` -- the copies of a patch's own new art. That is wanted rather
  than incidental: **the game's art is not published to GitHub.**
  ``new/index.md`` and ``new.json``
  come across and carry every name, count and size; the pictures stay on the
  machine that took the capture, and the page says so.
* **Leave the handler export out.** ``logic/handlers/`` and
  ``logic/_handlers.json`` are 17.6 MB on 1.22 that the archived bundle
  rebuilds. The rule pages and ``_rules.json`` stay: the rules are what a
  patch's diff is read for.

Measured on 1.20b: 712 files and 54 MB, 0.6s to copy and 0.17s to clear -- which
is nothing beside the minutes `update` already takes, and the reason this is not
behind a flag.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.store import generated_files, older_builds
from idleonwikibot.core.store.archive import Archive

#: The fixed name the newest capture is mirrored under. Committed, so it is also
#: the name that appears in every diff of this repository from here on.
LATEST = "latest"

#: What is not copied. Excluded by name rather than by size: the rule is "these
#: rebuild from the pak or the export", and a folder that happens to be small
#: this build is still one of them next build. `find.sqlite` is the search
#: index the export builds (130 MB on 1.22), never committed. `handlers` and
#: `_handlers.json` are the handler pages and their record (9.1 MB and 8.5 MB on
#: 1.22), which `update` and `logic --markdown` rebuild from the archived bundle.
#: `_run.json`, `_run/` and `_export.json` are the update's run record, its
#: step logs and the export's summary: they change on every run.
EXCLUDED = ("images", "find.sqlite", "handlers", "_handlers.json", "_run.json", "_run", "_export.json", "*.previous")


def refresh(exported_root: Path, label: str) -> int:
    """Mirror ``exported/<label>/`` onto ``exported/latest/``, and say how many.

    Args:
        exported_root: The live ``exported/`` tree.
        label: The capture to mirror. Its directory must already be written.

    Returns:
        Files written. Zero means the capture's own directory was empty, which
        is worth a caller noticing rather than reading as success.

    Raises:
        FileNotFoundError: If the capture has no directory. Refreshing from
            nothing would leave the committed folder holding the build before
            it under the newest build's name, which is worse than not
            refreshing at all.
    """
    source = exported_root / label
    if not generated_files.place(source).is_dir():
        raise FileNotFoundError(
            f"{source} does not exist, so `{LATEST}` cannot be refreshed from it."
        )
    # The default tree's `latest/` is this checkout's tracked copy, never the shared folder's.
    destination = paths.LATEST_ROOT if exported_root == paths.EXPORTED_ROOT else exported_root / LATEST
    if destination.is_symlink():
        # Unlinking is the one safe thing to do with a link here: `rmtree`
        # would follow it into whatever it points at.
        destination.unlink()
    elif destination.exists():
        shutil.rmtree(destination)
    for layer in paths.layers(source):
        shutil.copytree(layer, destination, ignore=shutil.ignore_patterns(*EXCLUDED), dirs_exist_ok=True)
    return sum(1 for path in destination.rglob("*") if path.is_file())


def retire_replaced(archive: Archive, label: str, sections_root: Path, exported_root: Path) -> str:
    """Make the build `label` replaced as the newest what an older build keeps (:func:`older_builds.retire`)."""
    before = [one.label for one in archive.in_build_order() if one.label != label]
    return older_builds.retire(before[-1], sections_root, exported_root) if before else "no older build to retire"
