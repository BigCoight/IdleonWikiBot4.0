"""``wiki-edit-once`` -- change one article, once, and claim nothing.

Every other command here writes pages the bot owns or sets up. This one edits a
page **a person wrote**, for the one job that needs it: swapping a hand-written
table for a call to the Cargo-backed template that replaces it. The rest of the
article -- its prose, its mechanics, its lore -- is untouched and stays theirs.

**No marker is written and no ownership is recorded.** The marker says *the next
run replaces this page*, which would be a lie here: there is no next run. After
this the bot has no more claim on the article than it had before, and the
existing marker guard still refuses it to every other command.

**One page, named on the command line, and no way to give it a list.** Both
arguments are single values. There is no flag taking many, no pattern, no file
of titles, and none should be added: the whole safety of this command is that
the person running it has typed out the one page they mean and read the diff of
what happens to it. A way to do fifty at once is the accident this exists to
avoid, with more steps.

`--adopt` on ``wiki-upload`` is the other tool for a page the bot did not write,
and it is not this one: it takes the page over and stamps the marker on it.
"""

from __future__ import annotations

import argparse
import difflib
from pathlib import Path

from idleonwikibot.core import credentials_file
from idleonwikibot.core.cli.common import add_api, api_for, fail
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, WikiError

#: How many lines of unchanged text to show around each change. Enough to see
#: which table is going, since that is the thing being decided.
CONTEXT = 3


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    once = subcommands.add_parser(
        "wiki-edit-once",
        help="Edit one article once, to point it at a generated table. Shows "
        "the diff and stops unless --upload is given.",
    )
    once.add_argument(
        "--page",
        required=True,
        help="The one page to edit, its full title. One page, not a list.",
    )
    once.add_argument(
        "--file",
        required=True,
        type=Path,
        help="A file holding the page's complete new text.",
    )
    add_api(once)
    once.add_argument(
        "--username",
        help="The wiki account. The password is never printed or stored.",
    )
    once.add_argument(
        "--credentials", type=Path, help="A credentials file other than the default."
    )
    once.add_argument(
        "--summary",
        default="Replace a hand-maintained table with the generated one",
        help="The edit summary. Says why on somebody else's page, so it matters.",
    )
    once.add_argument(
        "--upload",
        action="store_true",
        help="Actually make the edit. Without this nothing is sent.",
    )
    once.add_argument(
        "--yes", action="store_true", help="Do not ask. For a run with nobody watching."
    )
    once.set_defaults(handler=run_wiki_edit_once)


def run_wiki_edit_once(args: argparse.Namespace) -> int:
    try:
        wanted = args.file.read_text(encoding="utf-8")
    except OSError as error:
        return fail(error)
    if not wanted.strip():
        return fail(f"{args.file} is empty; that would blank {args.page}")

    wiki = Wiki(api_for(args.api))
    try:
        current = wiki.read(args.page)
    except WikiError as error:
        return fail(error)
    if current is None:
        return fail(
            f"{args.page!r} is not on the wiki. This edits an article that "
            f"exists; it does not create one."
        )
    if upload.is_ours(current):
        return fail(
            f"{args.page!r} carries the generated marker, so it is a page the "
            f"bot already owns and rewrites. Use the command that writes it "
            f"rather than editing it once."
        )
    if current == wanted:
        print(f"{args.page} already says exactly this; nothing to do.")
        return 0

    changed = _show(args.page, current, wanted)
    if not args.upload:
        print()
        print("dry run -- nothing was sent. Pass --upload to make this edit.")
        return 0
    if not args.yes and not _confirmed(args.page, changed):
        print("cancelled -- nothing was sent.")
        return 1

    try:
        username, password = upload.credentials(args.username, args.credentials)
    except credentials_file.CredentialsProblem as error:
        return fail(error)
    if not username or not password:
        return fail(
            f"no wiki account: pass --username, set ${upload.USER_VAR} and "
            f"${upload.PASSWORD_VAR}, or put both in "
            f"{args.credentials or credentials_file.credentials_home()}"
        )

    try:
        wiki.log_in(username, password)
        wiki.edit(args.page, wanted, args.summary)
    except WikiError as error:
        return fail(error)
    print(f"  edited {args.page}")
    return 0


def _show(title: str, current: str, wanted: str) -> int:
    """Print the diff, and answer how many lines it touches."""
    lines = list(
        difflib.unified_diff(
            current.splitlines(),
            wanted.splitlines(),
            fromfile=f"{title} (on the wiki)",
            tofile=f"{title} (proposed)",
            lineterm="",
            n=CONTEXT,
        )
    )
    delta = len(wanted) - len(current)
    print(
        f"{title}  {len(current):,} -> {len(wanted):,} bytes  "
        f"({'+' if delta >= 0 else ''}{delta:,})"
    )
    for line in lines:
        print(f"  {line}")
    return sum(1 for line in lines if line.startswith(("+", "-")))


def _confirmed(title: str, changed: int) -> bool:
    """Ask, having shown the diff, and take anything but yes for no."""
    print()
    print(
        f"This edits {title}, which nobody generated -- {changed} lines change. "
        f"No marker is written and the page stays its editors'."
    )
    try:
        return input("Confirm [y/N] ").strip().lower() in ("y", "yes")
    except (EOFError, OSError, KeyboardInterrupt):
        print()
        print("no answer; pass --yes for a run with nobody watching it")
        return False
