"""Where a credentials file is kept, and the places it is refused from: the wiki's and the game server's alike."""

from __future__ import annotations

import os
import stat
from pathlib import Path

from idleonwikibot.paths import MAIN_CHECKOUT

#: What a credentials file is called wherever it lives.
CREDENTIALS = "wiki-credentials.toml"


class CredentialsProblem(Exception):
    """A credentials file cannot be used, said without saying what is in it.

    One exception for two refusals -- kept somewhere unsafe, and not readable as
    TOML -- because the rule they share is the one that matters: **the message
    names the file and never its contents.** A parse error quoting the offending
    line would put a password in a traceback, which is the failure this whole
    module is arranged to avoid.
    """


def credentials_home(name: str = CREDENTIALS) -> Path:
    """The credentials **file** looked for when nobody names one, path and name.

    It returns the file, not the directory holding it, so it is used as it
    stands and never joined with :data:`CREDENTIALS` again. ``name`` is for a
    credential other than the wiki's -- each account keeps a file of its own,
    under the same rule.

    **Beside the checkout, never inside it.** A secret inside a working tree is
    a secret one ``git add -A`` from being published, and a published password
    cannot be unpublished -- the wiki keeps history and so does every clone. The
    directory the checkout sits in is outside every working tree, which
    :func:`check_safe` checks rather than assumes.

    **One file for a clone and all its worktrees.** It sits beside the main
    checkout wherever a worktree is kept, inside the main checkout included, so
    a credential fixed once is fixed for every worktree too.
    """
    return MAIN_CHECKOUT.parent / name


def check_safe(path: Path) -> None:
    """Refuse a credentials file kept somewhere a secret escapes from.

    Two refusals:

    - **inside a git working tree.** The file itself may be listed in
      `.gitignore` today; the rule a person keeps is not the rule the next
      ``git add -A`` follows, and this project's own history holds 49 builds to
      show that a file committed once stays. A ``.git`` that is a *file* counts,
      so a worktree is caught as well as a clone.
    - **readable by more than its owner**, where the platform says so in the
      mode bits. Windows does not use them -- `stat` reports 666 for every
      writable file there -- so the check is skipped rather than faked, and the
      first refusal still applies.

    Raises:
        CredentialsProblem: Naming the file and the rule, never its contents.
    """
    resolved = path.resolve()
    for folder in resolved.parents:
        if (folder / ".git").exists():
            raise CredentialsProblem(
                f"{path} is inside the git working tree at {folder}, where a "
                f"password is one `git add` from being published.\n"
                f"Keep it at {credentials_home(path.name)} instead."
            )
    if os.name == "nt":
        return
    mode = stat.S_IMODE(resolved.stat().st_mode)
    if mode & (stat.S_IRWXG | stat.S_IRWXO):
        raise CredentialsProblem(
            f"{path} is readable by more than its owner ({mode:03o}).\n"
            f"    chmod 600 {path}"
        )
