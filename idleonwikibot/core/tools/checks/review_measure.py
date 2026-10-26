"""Functions written twice: the merge review's "nothing repeated" check, measured.

Every function in the package is reduced to its syntax tree without its name, its
docstring or its line numbers. Two functions with the same tree do the same job
whatever they are called, and one of them belongs in the library. Read-only.
"""

from __future__ import annotations

import ast
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot.paths import PACKAGE_ROOT, REPO_ROOT

#: The fewest lines a function spans before a copy of it is worth reporting: a
#: one-line accessor repeated is not a helper waiting to be shared.
SHORTEST = 3


@dataclass(frozen=True)
class Copy:
    """One function of a repeated group: where it is."""

    path: str
    line: int
    name: str

    def __str__(self) -> str:
        return f"{self.path}:{self.line} {self.name}"


def repeated(root: Path = PACKAGE_ROOT, shortest: int = SHORTEST) -> list[list[Copy]]:
    """Each group of two or more functions under ``root`` with one tree, the largest groups first."""
    groups: dict[str, list[Copy]] = defaultdict(list)
    for path in sorted(root.rglob("*.py")):
        where = path.relative_to(REPO_ROOT).as_posix() if path.is_relative_to(REPO_ROOT) else str(path)
        for node in _functions(ast.parse(path.read_text(encoding="utf-8"))):
            if (node.end_lineno or node.lineno) - node.lineno + 1 < shortest:
                continue
            groups[_shape(node)].append(Copy(where, node.lineno, node.name))
    found = [copies for copies in groups.values() if len(copies) > 1]
    return sorted(found, key=lambda copies: (-len(copies), str(copies[0])))


def _functions(tree: ast.AST) -> Iterator[ast.FunctionDef | ast.AsyncFunctionDef]:
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            yield node


def _shape(node: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    body = node.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    bare = type(node)(name="_", args=node.args, body=body, decorator_list=node.decorator_list,
                      returns=node.returns, type_comment=None, type_params=[])
    return ast.dump(bare, annotate_fields=False, include_attributes=False)
