"""Keeping ``exported/latest/`` the newest capture, so git holds one diff of it.

``generated/`` is regenerable and ignored, with one exception: ``latest/`` is
committed (decision 141). One capture's data lives there under a fixed name, so
``git diff`` on it is exactly what a patch changed and history holds every
previous state without a directory per build. JSON and TypeScript delta well
between builds.

Nothing kept it current. It was copied in by hand on 2026-08-28 and would have
gone stale at the next capture, which is the failure mode of every folder whose
freshness is somebody's habit rather than a step.

Three rules, and each one is a thing that went wrong somewhere:

* **A real copy. Not a junction, not a symlink.** On 2026-08-28 a junction into
  ``archive/`` was followed by ``git worktree remove --force``, which deleted
  seven captures, both archived bundles and both paks through it. Nothing in
  this repository links to anything, ever.
* **Replace, do not merge.** A file the last capture had and this one does not
  must disappear, or the folder becomes the union of every build that has ever
  been captured and its diff stops meaning anything.
* **Leave ``images/`` out.** 15,000 PNGs that delta badly and rebuild from the
  archived pak on demand. ``.gitignore`` already excludes them, so writing them
  here would be silent waste rather than an error.

  The pattern matches a directory of that name at any depth, so it also catches
  ``new/images/`` -- the copies of a patch's own new art. That is wanted rather
  than incidental: the maintainer, 2026-08-30, *"I dont think its fine to have
  the images freely accessable on github."* ``new/index.md`` and ``new.json``
  come across and carry every name, count and size; the pictures stay on the
  machine that took the capture, and the page says so.

Measured on 1.20b: 712 files and 54 MB, 0.6s to copy and 0.17s to clear -- which
is nothing beside the minutes `update` already takes, and the reason this is not
behind a flag.
"""

from __future__ import annotations

import shutil
from pathlib import Path

#: The fixed name the newest capture is mirrored under. Committed, so it is also
#: the name that appears in every diff of this repository from here on.
LATEST = "latest"

#: What is not copied. Excluded by name rather than by size: the rule is "these
#: rebuild from the pak", and a folder that happens to be small this build is
#: still one of them next build.
EXCLUDED = ("images",)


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
    if not source.is_dir():
        raise FileNotFoundError(
            f"{source} does not exist, so `{LATEST}` cannot be refreshed from it."
        )
    destination = exported_root / LATEST
    if destination.is_symlink():
        # A link here is the 2026-08-28 hazard exactly, and unlinking it is the
        # one safe thing to do with it: `rmtree` would follow it.
        destination.unlink()
    elif destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns(*EXCLUDED))
    return sum(1 for path in destination.rglob("*") if path.is_file())
