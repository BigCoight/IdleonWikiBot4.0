"""`docs/app.md` against the app it describes, in both directions.

`docs/` held four pages and none of them was about the app, so the only
description of what its routes were for was the routing chain itself. A page
written by hand goes stale the day a route is added, which is what these
check -- the argument `commands --write` settles by generating its page off
the real parser, applied to a page that cannot be generated.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

from idleonwikibot.core.app import server

APP_DOC = Path(server.__file__).parents[3] / "docs" / "app.md"

#: A row of the doc's route table: the address, then the method.
_ROW = re.compile(r"^\| `(/[^`]*)` \| (GET|POST) \|")


def _get_routes() -> set[str]:
    """Every top-level name the GET chain dispatches on.

    Off the syntax tree rather than the text, and only `parts[0]`: the chain
    also compares `parts[1]` and `parts[3]` to narrow an `/api/...` shape, and
    those are not addresses a reader navigates to. A route added to the chain
    arrives here whatever it is called.
    """
    found = {"/"}  # `if not parts`, which no comparison names
    for node in (one for name in ("_route", "_route_work") for one in ast.walk(_function(name))):
        if not isinstance(node, ast.Compare):
            continue
        left = node.left
        if not (
            isinstance(left, ast.Subscript)
            and isinstance(left.slice, ast.Constant)
            and left.slice.value == 0
        ):
            continue
        for other in node.comparators:
            if isinstance(other, ast.Constant) and isinstance(other.value, str):
                found.add(f"/{other.value}")
    return found


def _post_routes() -> set[str]:
    """The whole paths `do_POST` accepts, which is how it compares them."""
    found: set[str] = set()
    for node in ast.walk(_function("do_POST")):
        if isinstance(node, ast.Tuple):
            found |= {
                one.value
                for one in node.elts
                if isinstance(one, ast.Constant) and isinstance(one.value, str)
            }
    return found


def _function(name: str) -> ast.FunctionDef:
    tree = ast.parse(Path(server.__file__).read_text(encoding="utf-8"))
    return next(
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef) and node.name == name
    )


def _described() -> tuple[set[str], set[str]]:
    """What the doc's table lists: GET names, and POST paths."""
    gets: set[str] = set()
    posts: set[str] = set()
    for line in APP_DOC.read_text(encoding="utf-8").splitlines():
        match = _ROW.match(line)
        if not match:
            continue
        address, method = match.group(1), match.group(2)
        if method == "POST":
            posts.add(address)
        else:
            head = address.strip("/").split("/")[0]
            gets.add(f"/{head}" if head else "/")
    return gets, posts


def test_the_app_has_a_page_and_the_readme_points_at_it() -> None:
    assert APP_DOC.is_file()
    readme = (APP_DOC.parent.parent / "README.md").read_text(encoding="utf-8")
    assert "docs/app.md" in readme


def test_every_route_the_server_answers_is_described() -> None:
    gets, posts = _described()
    missing = (_get_routes() - gets) | (_post_routes() - posts)
    assert not missing, (
        f"{sorted(missing)} is served and docs/app.md does not describe it. "
        f"A route nobody wrote down is one nobody knows is there."
    )


def test_every_route_described_is_one_the_server_answers() -> None:
    # The direction a stale page fails first: a route renamed or withdrawn
    # leaves a paragraph behind saying it is still here.
    gets, posts = _described()
    invented = (gets - _get_routes()) | (posts - _post_routes())
    assert not invented, (
        f"{sorted(invented)} is described in docs/app.md and the server does "
        f"not route it."
    )


def test_the_table_is_actually_being_read() -> None:
    # A guard on the two above: a pattern that stopped matching would make
    # both of them pass over an empty set and prove nothing.
    gets, posts = _described()
    assert len(gets) >= 8
    # `/run` and `/jobs/cancel`, `/review/decide`, the labelling screen's rows,
    # preview and save, the capture view's offer and save, the commit
    # view's commit, undo, push and tests, the subject builder's draft,
    # preview and write, and the update page's tick and question.
    assert len(posts) == 17
