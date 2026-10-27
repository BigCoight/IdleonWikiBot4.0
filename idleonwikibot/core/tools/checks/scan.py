"""One read of the code for every guard: each Python file reduced once to the facts the checks count.

A guard test used to parse the whole package for itself; the checks read the same files
again and again. ``scan(root)`` returns each file's ``FileFacts``, computed in one pass over
its syntax tree and kept on disk keyed on the file's path and contents, so a run parses only
the files that changed since the last. Read-only apart from that cache.
"""

from __future__ import annotations

import ast
import hashlib
import os
import pickle
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from idleonwikibot.paths import REPO_ROOT

CACHE_FOLDER = REPO_ROOT / ".guard_cache"
#: Bumped when ``FileFacts`` changes shape, so an older cache is read as empty.
VERSION = "1"


@dataclass(frozen=True)
class Function:
    """One function: where it is, whether it is decorated, and its tree without name or docstring."""

    name: str
    line: int
    end: int
    decorated: bool
    shape: str

    @property
    def span(self) -> int:
        return self.end - self.line + 1


@dataclass(frozen=True)
class FileFacts:
    """What the guard checks count in one file."""

    lines: int
    length: int
    docstrings: tuple[tuple[int, int], ...]
    imports: tuple[tuple[str, tuple[str, ...]], ...]
    prints: int
    broad_excepts: int
    raw_calls: int
    any_uses: int
    functions: tuple[Function, ...]
    names: frozenset[str]
    prefixes: frozenset[str]
    words: tuple[str, ...]


@dataclass(frozen=True)
class Scanned:
    """A file under a scanned root: its path from the root, the file, its text and its facts."""

    rel: str
    path: Path
    text: str
    facts: FileFacts


def _dotted(rel: str) -> str:
    parts = rel.removesuffix(".py").split("/")
    return ".".join(["idleonwikibot", *(parts[:-1] if parts[-1] == "__init__" else parts)])


def _import_rows(node: ast.AST, here: str) -> list[tuple[str, tuple[str, ...]]]:
    package = _dotted(here).rsplit(".", 0 if here.endswith("__init__.py") else 1)[0]
    if isinstance(node, ast.Import):
        return [(one.name, ()) for one in node.names]
    if isinstance(node, ast.ImportFrom):
        module = node.module or ""
        if node.level:
            base = package.split(".")[: len(package.split(".")) - node.level + 1]
            module = ".".join([*base, module] if module else base)
        return [(module, tuple(one.name for one in node.names))]
    return []


def _imports_only(node: ast.stmt) -> bool:
    return isinstance(node, ast.If) and all(isinstance(one, ast.Import | ast.ImportFrom) for one in node.body)


def code_length(text: str, tree: ast.Module) -> int:
    """The lines of ``text`` outside its import block: the module's leading imports
    (``if TYPE_CHECKING:`` blocks of imports among them), first to last."""
    body = tree.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
        body = body[1:]
    imports = []
    for node in body:
        if not (isinstance(node, ast.Import | ast.ImportFrom) or _imports_only(node)):
            break
        imports.append(node)
    lines = len(text.splitlines())
    if not imports:
        return lines
    return lines - ((imports[-1].end_lineno or imports[-1].lineno) - imports[0].lineno + 1)


def _shape(node: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    body = node.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) \
            and isinstance(body[0].value.value, str):
        body = body[1:]
    bare = type(node)(name="_", args=node.args, body=body, decorator_list=node.decorator_list,
                      returns=node.returns, type_comment=None, type_params=[])
    return ast.dump(bare, annotate_fields=False, include_attributes=False)


def facts_of(rel: str, text: str) -> FileFacts:
    """Reduce one file to its facts in a single walk of its tree."""
    tree = ast.parse(text)
    docstrings: list[tuple[int, int]] = []
    imports: list[tuple[str, tuple[str, ...]]] = []
    functions: list[Function] = []
    names: set[str] = set()
    prefixes: set[str] = set()
    words: list[str] = []
    counts = {"print": 0, "broad": 0, "raw": 0, "any": 0}
    for n in ast.walk(tree):
        if isinstance(n, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
            first = n.body[0] if n.body else None
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                docstrings.append((first.lineno, first.end_lineno or first.lineno))
        if isinstance(n, ast.FunctionDef | ast.AsyncFunctionDef):
            functions.append(Function(n.name, n.lineno, n.end_lineno or n.lineno, bool(n.decorator_list), _shape(n)))
        elif isinstance(n, ast.Name):
            names.add(n.id)
            counts["any"] += n.id == "Any"
        elif isinstance(n, ast.Attribute):
            names.add(n.attr)
            counts["any"] += n.attr == "Any"
        elif isinstance(n, ast.alias):
            names.add(n.name.split(".")[-1])
        elif isinstance(n, ast.JoinedStr):
            prefixes.update(
                part.value for part in n.values
                if isinstance(part, ast.Constant) and isinstance(part.value, str) and len(part.value) >= 3
            )
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):
            words.append(n.value)
        elif isinstance(n, ast.Call):
            if isinstance(n.func, ast.Name) and n.func.id == "print":
                counts["print"] += 1
            elif isinstance(n.func, ast.Attribute) and n.func.attr == "_call":
                counts["raw"] += 1
        elif isinstance(n, ast.ExceptHandler) and (
            n.type is None or (isinstance(n.type, ast.Name) and n.type.id in ("Exception", "BaseException"))
        ):
            counts["broad"] += 1
        imports += _import_rows(n, rel)
    return FileFacts(
        lines=len(text.splitlines()), length=code_length(text, tree), docstrings=tuple(docstrings),
        imports=tuple(imports), prints=counts["print"], broad_excepts=counts["broad"], raw_calls=counts["raw"],
        any_uses=counts["any"], functions=tuple(functions), names=frozenset(names), prefixes=frozenset(prefixes),
        words=tuple(words),
    )


def _cache_file(root: Path) -> Path:
    return CACHE_FOLDER / f"scan-{hashlib.sha1(str(root).encode()).hexdigest()}.pickle"


def _load(root: Path) -> dict[str, FileFacts]:
    try:
        with _cache_file(root).open("rb") as handle:
            version, rows = pickle.load(handle)  # noqa: S301 -- our own cache file
    except (OSError, EOFError, pickle.UnpicklingError, ValueError, AttributeError, ImportError):
        return {}
    return rows if version == VERSION else {}


def _save(root: Path, rows: dict[str, FileFacts]) -> None:
    target = _cache_file(root)
    try:
        CACHE_FOLDER.mkdir(exist_ok=True)
        scratch = target.with_suffix(f".{os.getpid()}.tmp")
        with scratch.open("wb") as handle:
            pickle.dump((VERSION, rows), handle, protocol=pickle.HIGHEST_PROTOCOL)
        scratch.replace(target)
    except OSError:
        return


def _facts_of_pair(pair: tuple[str, str]) -> FileFacts:
    return facts_of(*pair)


@cache
def scan(root: Path) -> tuple[Scanned, ...]:
    """Every Python file under ``root``, sorted, with its facts (read from the cache where the contents match)."""
    cached = _load(root)
    found: list[tuple[str, Path, str, str]] = []
    for path in sorted(root.rglob("*.py")):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        found.append((rel, path, text, hashlib.sha1(f"{rel}|{text}".encode()).hexdigest()))
    keys = [key for _rel, _path, _text, key in found if key not in cached]
    missing = [(rel, text) for rel, _path, text, key in found if key not in cached]
    if len(missing) > len(found) // 2:
        with ProcessPoolExecutor() as pool:
            computed = list(pool.map(_facts_of_pair, missing, chunksize=20))
    else:
        computed = [facts_of(*pair) for pair in missing]
    kept = {**cached, **dict(zip(keys, computed, strict=True))}
    kept = {key: kept[key] for _rel, _path, _text, key in found}
    if kept.keys() != cached.keys():
        _save(root, kept)
    return tuple(Scanned(rel, path, text, kept[key]) for rel, path, text, key in found)
