"""No fact reads the bundle's source with a regex: every reader walks the syntax tree.

A regex over the bundle's text breaks when the minifier renames a variable or
reorders a sum; the tree does not. Regex is kept only where the tree cannot
read the value -- on a value the tree already isolated, such as a string
literal's contents -- and each such use is listed in :data:`ALLOWED` with why.
A tree-sitter query's ``#match?`` predicate is a regex over a node's text, and
counts as one.

The scan covers every module under ``idleonwikibot/facts`` and every
``core/extract`` module one of them imports. A use of ``re`` or of ``#match?``
is counted by the function it is in (``<module>`` for one at module level, a
compiled pattern among them).
"""

from __future__ import annotations

import ast
from pathlib import Path

from idleonwikibot import paths

PACKAGE = paths.REPO_ROOT / "idleonwikibot"

#: Each allowed use, by module and function, and why the tree cannot read it.
ALLOWED: dict[tuple[str, str], str] = {
    ("core/extract/evaluate_values.py", "<module>"): "a numeric literal's text, isolated by the tree, is told hex, octal or binary",
    ("facts/shapes/offer.py", "snake"): "a fact's name is made from a hole's name, not from the bundle",
    ("facts/shapes/writer.py", "<module>"): "a declared fact's name is checked, not the bundle",
    ("facts/world_3/construction/basic_cog_roll.py", "<module>"): "a reward's and a body's names, string literals the shape isolated, are split",
}

#: The query predicates that test a node's text with a regex.
PREDICATES = ("#match?", "#not-match?")


def scanned() -> list[Path]:
    """Every module of ``facts``, and every ``core/extract`` module one imports."""
    facts = sorted((PACKAGE / "facts").rglob("*.py"))
    helpers: set[Path] = set()
    for path in facts:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and (node.module or "").startswith("idleonwikibot.core.extract"):
                helper = PACKAGE / Path(*node.module.split(".")[1:]).with_suffix(".py")  # type: ignore[union-attr]
                if helper.exists():
                    helpers.add(helper)
    return facts + sorted(helpers)


def regex_uses(path: Path) -> set[str]:
    """The functions of ``path`` that use the ``re`` module or write a regex
    query predicate, ``<module>`` for a use outside every function."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found: set[str] = set()

    def visit(node: ast.AST, inside: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef):
                visit(child, child.name if inside == "<module>" else f"{inside}.{child.name}")
                continue
            if isinstance(child, ast.Attribute) and isinstance(child.value, ast.Name) and child.value.id == "re":
                found.add(inside)
            if isinstance(child, ast.ImportFrom) and child.module == "re":
                found.add(inside)
            if isinstance(child, ast.Constant) and isinstance(child.value, str) \
                    and any(one in child.value for one in PREDICATES):
                found.add(inside)
            visit(child, inside)

    visit(tree, "<module>")
    return found


def all_uses() -> set[tuple[str, str]]:
    return {
        (path.relative_to(PACKAGE).as_posix(), function)
        for path in scanned()
        for function in regex_uses(path)
    }


def test_no_fact_reads_the_bundles_source_with_a_regex() -> None:
    unlisted = all_uses() - ALLOWED.keys()
    assert not unlisted, f"regex where the syntax tree should be walked: {sorted(unlisted)}"


def test_every_listed_use_is_still_there() -> None:
    uses = all_uses()
    stale = ALLOWED.keys() - uses
    assert not stale, f"listed, but no longer uses a regex: {sorted(stale)}"


def test_the_scan_finds_a_compiled_pattern_and_a_call_in_a_method(tmp_path: Path) -> None:
    module = tmp_path / "one.py"
    module.write_text(
        "import re\nP = re.compile('x')\nclass A:\n    def f(self):\n        return re.search('y', 'z')\n",
        encoding="utf-8",
    )
    assert regex_uses(module) == {"<module>", "f"}


def test_the_scan_finds_a_regex_query_predicate(tmp_path: Path) -> None:
    module = tmp_path / "one.py"
    module.write_text(
        "def f(root):\n    return matches(root, '((string) @s (#match? @s \"^x\"))')\n",
        encoding="utf-8",
    )
    assert regex_uses(module) == {"f"}
