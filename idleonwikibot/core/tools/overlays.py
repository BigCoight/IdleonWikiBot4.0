"""Each branch's overlay in the shared generated folder: listed, or one removed by name.

A worktree writes what it rebuilds into ``generated/branches/<branch>/`` inside the
main checkout's generated folder and reads everything else from the shared folder
(:mod:`idleonwikibot.paths`). An overlay is removed with its branch at merge, by its
name and a file at a time; never several at once.

    python -m idleonwikibot.core.tools.overlays                    # list them
    python -m idleonwikibot.core.tools.overlays --remove <branch>  # remove one
"""

from __future__ import annotations

import sys
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.store.rederived_cache import NotOurs, Removed, remove_entry


def folder() -> Path:
    """Where the overlays are: one folder per branch, under the shared generated folder."""
    return paths.SHARED_GENERATED_ROOT / paths.BRANCHES


def held(root: Path) -> list[str]:
    """The branches with an overlay under `root`, by folder name."""
    return sorted(one.name for one in root.iterdir() if one.is_dir()) if root.is_dir() else []


def remove(branch: str, root: Path) -> Removed:
    """Remove one branch's overlay under `root` (a ``/`` in the name is ``-``), a file at a time.

    Raises:
        KeyError: If `root` holds no overlay of that name; a name that leaves `root` is none.
        NotOurs: If anything in it is a link; nothing past it is removed.
    """
    name = branch.replace("/", "-")
    overlay = root / name
    if name in {"", ".", ".."} or overlay.parent != root or not overlay.is_dir():
        raise KeyError(branch)
    return remove_entry(overlay)


def main(argv: list[str]) -> int:
    root = folder()
    if not argv:
        print("\n".join(held(root)) or f"no overlays under {root}")
        return 0
    if len(argv) != 2 or argv[0] != "--remove":
        print("usage: overlays [--remove <branch>]", file=sys.stderr)
        return 2
    try:
        removed = remove(argv[1], root)
    except KeyError:
        print(f"no overlay named {argv[1]!r} under {root}", file=sys.stderr)
        return 1
    except NotOurs as error:
        print(error, file=sys.stderr)
        return 1
    print(f"{root / argv[1]}: {removed.render()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
