"""Every catch of a refused rule reports it, re-raises, or says why the refusal is the answer.

A rule refused while a repository builds a row is a value lost: it is
reported through ``Repository.refused`` (which names the row and the term, and
holds the repository off the changelog) or raised again. A refusal its
repository means is a :class:`ReadsSave`, and catching that alone is the row's
own answer. A probe -- a library helper trying a value before it falls back to
a formula -- states so in a ``# Probe:`` comment opening the handler.
"""

from __future__ import annotations

import ast
from pathlib import Path

from idleonwikibot.core.logic.run_rule import ReadsSave, RuleRefused, refused_problem
from idleonwikibot.paths import PACKAGE_ROOT

PROBE = "# Probe:"


def _names(node: ast.expr | None) -> set[str]:
    if node is None:
        return set()
    if isinstance(node, ast.Tuple):
        return {one.id for one in node.elts if isinstance(one, ast.Name)}
    return {node.id} if isinstance(node, ast.Name) else set()


def _reports(nodes: list[ast.stmt] | ast.AST, names: set[str]) -> bool:
    """Whether ``nodes`` raise, or call ``refused`` with one of ``names``."""
    for one in ast.walk(nodes if isinstance(nodes, ast.AST) else ast.Module(body=nodes, type_ignores=[])):
        if isinstance(one, ast.Raise):
            return True
        if (
            isinstance(one, ast.Call)
            and isinstance(one.func, ast.Attribute)
            and one.func.attr == "refused"
            and any(isinstance(arg, ast.Name) and arg.id in names for arg in one.args)
        ):
            return True
    return False


def _kept(handler: ast.ExceptHandler) -> set[str]:
    """The names the handler stores its error in, to be reported later in the function."""
    kept: set[str] = set()
    for one in ast.walk(ast.Module(body=handler.body, type_ignores=[])):
        if isinstance(one, ast.Assign) and any(
            isinstance(value, ast.Name) and value.id == handler.name for value in ast.walk(one.value)
        ):
            for target in one.targets:
                kept |= {name.id for name in ast.walk(target) if isinstance(name, ast.Name)}
    return kept - {"found", "formula", "curve", "value"}


def silent_catches(root: Path) -> list[str]:
    """Every ``except`` catching :class:`RuleRefused` that neither reports, re-raises nor names a probe."""
    found: list[str] = []
    for path in sorted(root.rglob("*.py")):
        source = path.read_text(encoding="utf-8")
        lines = source.splitlines()
        tree = ast.parse(source)
        functions = [one for one in ast.walk(tree) if isinstance(one, ast.FunctionDef | ast.AsyncFunctionDef)]
        for handler in (one for one in ast.walk(tree) if isinstance(one, ast.ExceptHandler)):
            caught = _names(handler.type)
            if RuleRefused.__name__ not in caught:
                continue
            opening = lines[handler.body[0].lineno - 2].strip() if handler.body else ""
            if opening.startswith(PROBE):
                continue
            if _reports(handler.body, {handler.name} if handler.name else set()):
                continue
            kept = _kept(handler) if handler.name else set()
            around = [one for one in functions if one.lineno <= handler.lineno <= (one.end_lineno or 0)]
            if kept and around and _reports(around[-1], kept):
                continue
            found.append(f"{path.relative_to(root.parent)}:{handler.lineno}")
    return found


class TestNoSilentRefusals:
    def test_no_catch_swallows_a_refusal(self) -> None:
        assert silent_catches(PACKAGE_ROOT) == []

    def test_a_planted_silent_catch_is_found(self, tmp_path: Path) -> None:
        package = tmp_path / "pkg"
        package.mkdir()
        (package / "planted.py").write_text(
            "def build(rows):\n"
            "    try:\n"
            "        run(rows)\n"
            "    except RuleRefused:\n"
            "        found = None\n",
            encoding="utf-8",
        )
        assert silent_catches(package) == [f"{Path('pkg', 'planted.py')}:4"]

    def test_the_reported_line_names_the_row_and_the_term(self) -> None:
        said = refused_problem("SushiUpgradeFillsRepo", "row 6", RuleRefused("`Spelunk[60]` is not bound"))
        assert said == "SushiUpgradeFillsRepo: row 6 refused a read: `Spelunk[60]` is not bound"

    def test_a_meant_refusal_is_a_refusal(self) -> None:
        assert issubclass(ReadsSave, RuleRefused)
