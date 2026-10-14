"""What changed in this checkout since the last commit, and committing it on a press.

The commit view lists every changed file with its diff. Every file is ticked
except paths under ``.claude/``, which is the agents' workspace and not the
bot's; only ticked files are committed, and nothing is committed until the
Commit button is pressed. A commit the app makes carries :data:`TRAILER`.

**Undo** takes back the app's last commit with ``git reset --mixed HEAD~1``, so
its changes return to this view and nothing is lost -- and only while that
commit is still HEAD, carries the trailer, and is on no remote branch. A pushed
commit is history other people may have, and resetting it would rewrite it.

**The touched tests** are the changed ``tests/test_*.py`` files and every test
file that names a changed module's dotted path. They run as a job; the view
shows their result beside the Commit button.

Every git call here is quick and read-only except ``commit`` and ``reset``. A
push reaches the network and may wait on credentials, so it runs as a job.
"""

from __future__ import annotations

import hashlib
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

#: The line every commit the app makes ends with; Undo looks for it.
TRAILER = "Committed-from: app"

#: Paths never ticked by default.
UNTICKED = (".claude/",)

#: The most of one file's diff the page shows.
DIFF_SHOWN = 200_000


class Refused(Exception):
    """The repository is not in a state where this can be done."""


@dataclass(frozen=True, slots=True)
class Changed:
    """One changed path."""

    path: str
    #: ``git status``'s two letters: `` M``, ``A ``, ``??``, `` D``.
    status: str
    diff: str
    ticked: bool


@dataclass(frozen=True, slots=True)
class Head:
    """The last commit, and whether Undo may take it back."""

    sha: str
    subject: str
    by_app: bool
    pushed: bool

    @property
    def undoable(self) -> bool:
        return self.by_app and not self.pushed


def git(root: Path, *arguments: str, check: bool = True) -> str:
    """Run git in ``root`` and return what it printed.

    Raises:
        Refused: When ``check`` is set and git fails, with git's own words.
    """
    done = subprocess.run(  # noqa: S603 - git, with arguments built here
        ["git", "-c", "core.quotepath=off", *arguments],  # noqa: S607
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if check and done.returncode != 0:
        raise Refused((done.stderr or done.stdout).strip() or f"git {arguments[0]} failed")
    return done.stdout


def blocked(root: Path) -> str | None:
    """Why nothing can be committed here now, or None."""
    if not git(root, "symbolic-ref", "-q", "HEAD", check=False).strip():
        return "HEAD is detached: check out a branch before committing."
    git_dir = Path(git(root, "rev-parse", "--git-dir").strip())
    git_dir = git_dir if git_dir.is_absolute() else root / git_dir
    for marker, what in (("MERGE_HEAD", "a merge"), ("REBASE_HEAD", "a rebase"),
                         ("CHERRY_PICK_HEAD", "a cherry-pick")):
        if (git_dir / marker).exists():
            return f"{what} is in progress: finish or abort it in a terminal first."
    return None


def branch(root: Path) -> str:
    return git(root, "branch", "--show-current").strip() or "(detached)"


def _entries(root: Path) -> list[tuple[str, str]]:
    """``(status, path)`` for every changed path, untracked files one by one."""
    raw = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    found: list[tuple[str, str]] = []
    parts = raw.split("\0")
    index = 0
    while index < len(parts):
        entry = parts[index]
        index += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2], entry[3:]
        if "R" in status or "C" in status:
            index += 1  # the rename's source path follows; the new path is the change
        found.append((status, path))
    return found


def _tracked_diffs(root: Path) -> dict[str, str]:
    """Every tracked file's diff against HEAD, from one ``git diff``, by path.

    One call for the whole tree rather than one per file: a checkout with fifty
    changed files would otherwise spend seconds starting git.
    """
    text = git(root, "diff", "HEAD", "--no-color", "--no-ext-diff", check=False)
    found: dict[str, str] = {}
    for chunk in re.split(r"(?m)^(?=diff --git )", text):
        if not chunk.startswith("diff --git a/"):
            continue
        both = chunk.split("\n", 1)[0][len("diff --git a/"):]
        # `a/<path> b/<path>`: the two halves are the same path for anything
        # but a rename, so the first half is the first (len - 3) / 2 characters.
        found[both[: (len(both) - 3) // 2]] = chunk
    return found


def _untracked_diff(root: Path, path: str) -> str:
    """A new file as a diff that adds every line; a binary file says so."""
    data = (root / path).read_bytes()
    if b"\0" in data[:8000]:
        return f"Binary file {path}, {len(data)} bytes\n"
    lines = data.decode("utf-8", errors="replace").splitlines()
    head = f"--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{len(lines)} @@\n"
    return head + "".join(f"+{line}\n" for line in lines)


def _shown(text: str) -> str:
    if len(text) > DIFF_SHOWN:
        return text[:DIFF_SHOWN] + f"\n... {len(text) - DIFF_SHOWN} more characters not shown\n"
    return text


def changes(root: Path) -> list[Changed]:
    """Every changed path with its diff, ticked unless it is under :data:`UNTICKED`."""
    tracked = _tracked_diffs(root)
    return [
        Changed(
            path,
            status,
            _shown(_untracked_diff(root, path) if status == "??" else tracked.get(path, "")),
            not path.startswith(UNTICKED),
        )
        for status, path in _entries(root)
    ]


def fingerprint(root: Path) -> str:
    """A digest of the working tree's changes, to tell one set from the next."""
    text = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
    text += git(root, "diff", "HEAD", check=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def head(root: Path) -> Head | None:
    """The last commit, or None in a repository with none."""
    shown = git(root, "log", "-1", "--format=%H%x00%s%x00%B", check=False)
    if not shown.strip():
        return None
    sha, subject, body = shown.split("\0", 2)
    remote = git(root, "branch", "-r", "--contains", sha, check=False).strip()
    return Head(sha, subject, TRAILER in body.splitlines(), bool(remote))


def module_of(path: str) -> str | None:
    """``idleonwikibot.core.app.jobs`` for its file; None for anything not a module."""
    if not path.endswith(".py") or not path.startswith("idleonwikibot/"):
        return None
    dotted = path[: -len(".py")].replace("/", ".")
    return dotted.removesuffix(".__init__")


def touched_tests(root: Path, paths: list[str]) -> list[str]:
    """The test files a change touches, as paths relative to ``root``."""
    found = {
        path for path in paths
        if path.startswith("tests/") and Path(path).name.startswith("test_")
        and path.endswith(".py") and (root / path).is_file()
    }
    modules = [one for one in map(module_of, paths) if one is not None]
    if modules:
        for test in sorted((root / "tests").rglob("test_*.py")):
            text = test.read_text(encoding="utf-8", errors="replace")
            if any(module in text for module in modules):
                found.add(test.relative_to(root).as_posix())
    return sorted(found)


def commit(root: Path, message: str, paths: list[str]) -> str:
    """Commit exactly ``paths`` with ``message`` and the trailer; the new sha.

    Raises:
        Refused: On an empty message, no paths, a path that has not changed,
            or a repository that cannot take a commit now.
    """
    reason = blocked(root)
    if reason:
        raise Refused(reason)
    message = message.strip()
    if not message:
        raise Refused("A commit needs a message.")
    if not paths:
        raise Refused("Tick at least one file to commit.")
    changed = {path for _status, path in _entries(root)}
    unknown = sorted(set(paths) - changed)
    if unknown:
        raise Refused(f"Not changed, so not committed: {', '.join(unknown)}")
    git(root, "add", "-A", "--", *paths)
    git(root, "commit", "-m", f"{message}\n\n{TRAILER}", "--", *paths)
    return git(root, "rev-parse", "HEAD").strip()


def undo(root: Path) -> Head:
    """Take back the app's last commit, keeping its changes; the commit undone.

    Raises:
        Refused: When HEAD is not the app's, has been pushed, or has no parent.
    """
    reason = blocked(root)
    if reason:
        raise Refused(reason)
    last = head(root)
    if last is None or not last.by_app:
        raise Refused("The last commit was not made by the app, so Undo leaves it alone.")
    if last.pushed:
        raise Refused("The last commit is on a remote branch; take it back with git revert.")
    if not git(root, "rev-parse", "--verify", "-q", "HEAD~1", check=False).strip():
        raise Refused("The last commit is the repository's first; there is nothing to go back to.")
    git(root, "reset", "--mixed", "HEAD~1")
    return last


__all__ = [
    "TRAILER",
    "Changed",
    "Head",
    "Refused",
    "blocked",
    "branch",
    "changes",
    "commit",
    "fingerprint",
    "git",
    "head",
    "module_of",
    "touched_tests",
    "undo",
]
