"""The code one piece of the package reaches: the modules it imports, theirs, and the override files they name.

A stored result is reused while the code that made it is unchanged. Hashing the whole package
(:func:`~core.store.fingerprint.code_digest`) is safe and reruns everything on any edit; hashing what the
piece reaches reruns only what an edit can change.

**The reach is read from the source, and errs towards more.** An import counts wherever it is written, inside a
function too; a package's ``__init__`` counts with each of its modules; a ``TYPE_CHECKING`` import, which never
runs, does not. A module reaches an override file when a string in it is the file's stem, which is how every
reader names one (:func:`repos._core.overrides.loader.load`, and a file model's ``stem``).

**What the source does not name is not here**: a walk of the registry (every repository, every fact) is an ask,
which the recorder notes as it happens (:mod:`repos._core.reads`) and the key follows from there.
"""

from __future__ import annotations

import ast
import json
import os
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.fingerprint import digest_file, digest_text

PACKAGE = paths.PACKAGE_ROOT.name

#: The command line's list of commands: it imports every command to add its arguments and decides nothing
#: one of them does, so a module beside it does not reach it.
COMMAND_LIST = f"{PACKAGE}.core.cli"

#: The end of an entry naming every module under a package, where a walk of the folder finds them.
EVERY = ".*"

#: The end of an entry naming a package's modules by their places alone, for what reads where they are and not
#: what they do.
PLACES = ".?"

#: The modules that import repositories only to ask a loader for them, by the start of a repository's module. Work
#: that records each repository it asked for, and takes that repository's own code into its key, is not also
#: reached by one it never asked for.
ASKS_ONLY = tuple(f"{PACKAGE}.{one}" for one in (
    "repos._core.repository_rows", "core.wiki.source", "core.wiki.rule_formula",
    "views.enemies.enemy_articles", "views.item_titles", "views.talent_links",
))

#: What the place of a repository's own module starts with, and what it does not: the machinery is reached.
REPOSITORIES, MACHINERY = f"{PACKAGE}.repos.", f"{PACKAGE}.repos._core"

#: Where what each source file names is kept, by the file's content: parsing the package takes
#: seconds, which every command that asks for one key would pay.
KEPT = paths.CACHE_ROOT / "code-reach.json"

#: Raised when what is read from a source file changes.
FORMAT = "2"


@dataclass(frozen=True)
class Named:
    """What one source file names: the modules it imports, and every string that could be a file's stem."""

    imports: tuple[str, ...]
    words: tuple[str, ...]


def _type_checking(node: ast.If) -> bool:
    test = node.test
    return (isinstance(test, ast.Name) and test.id == "TYPE_CHECKING") or (
        isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING"
    )


def _running(node: ast.AST) -> Iterator[ast.AST]:
    """Every node under ``node`` but the body of an ``if TYPE_CHECKING`` and the names ``__all__`` lists."""
    for child in ast.iter_child_nodes(node):
        yield child
        if isinstance(child, ast.If) and _type_checking(child):
            for other in child.orelse:
                yield other
                yield from _running(other)
            continue
        if isinstance(child, ast.Assign) and any(isinstance(one, ast.Name) and one.id == "__all__" for one in child.targets):
            continue
        yield from _running(child)


def named(source: str, module: str, is_package: bool = False) -> Named:
    """What the source of ``module`` names."""
    imports: set[str] = set()
    words: set[str] = set()
    package = module if is_package else module.rpartition(".")[0]
    for node in _running(ast.parse(source)):
        if isinstance(node, ast.Import):
            imports |= {one.name for one in node.names}
        elif isinstance(node, ast.ImportFrom):
            above = package.split(".")[: len(package.split(".")) - node.level + 1] if node.level else []
            base = ".".join([*above, *([node.module] if node.module else [])])
            imports.add(base)
            imports |= {f"{base}.{one.name}" for one in node.names}
        elif isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.isidentifier():
            words.add(node.value)
    ours = {one for one in imports if one == PACKAGE or one.startswith(f"{PACKAGE}.")}
    return Named(tuple(sorted(ours)), tuple(sorted(words)))


@dataclass
class CodeReach:
    """The package under ``root``: each module's file, what it names, and what it reaches."""

    root: Path = paths.PACKAGE_ROOT
    kept: Path | None = KEPT
    files: dict[str, Path] = field(default_factory=dict)
    #: Each override file's stem to its files (a split stem's are a folder).
    overrides: dict[str, tuple[Path, ...]] = field(default_factory=dict)
    _named: dict[str, Named] = field(default_factory=dict)
    _direct: dict[str, frozenset[str]] = field(default_factory=dict)
    _digests: dict[tuple[bool | str, ...], str] = field(default_factory=dict)
    #: Each file's line in a digest: its place in the package and its content's.
    _lines: dict[Path, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        for folder, folders, names in os.walk(self.root):
            folders[:] = sorted(one for one in folders if one != "__pycache__")
            here = Path(folder)
            for name in names:
                if name.endswith(".py"):
                    parts = (PACKAGE, *(here / name).relative_to(self.root).with_suffix("").parts)
                    self.files[".".join(parts[:-1] if parts[-1] == "__init__" else parts)] = here / name
        for path in sorted((self.root / "overrides").glob("*/*")):
            if path.suffix == ".toml":
                self.overrides[path.stem] = (path,)
            elif path.is_dir() and (held := tuple(sorted(path.glob("*.toml")))):
                self.overrides[path.name] = held
        self._read()

    def _read(self) -> None:
        """What every module names, from the kept file where its content is there."""
        held = _load(self.kept) if self.kept is not None else {}
        now: dict[str, Named] = {}
        for module, path in self.files.items():
            key = digest_text(FORMAT, module, digest_file(path))
            one = held.get(key)
            if one is None:
                one = named(path.read_text(encoding="utf-8"), module, path.name == "__init__.py")
            now[key] = self._named[module] = one
        if self.kept is not None and now.keys() - held.keys():
            _save(self.kept, now)

    def _module(self, name: str) -> str | None:
        """The module an imported name is, or is in."""
        while name and name not in self.files:
            name = name.rpartition(".")[0]
        return name or None

    def direct(self, module: str) -> frozenset[str]:
        """The modules ``module`` imports, with the packages they and it are in."""
        if module not in self._direct:
            found = {one for name in self._named[module].imports if (one := self._module(name)) is not None}
            for one in (module, *found):
                above = one.rpartition(".")[0]
                while above:
                    if above in self.files:
                        found.add(above)
                    above = above.rpartition(".")[0]
            self._direct[module] = frozenset(found - {module, COMMAND_LIST})
        return self._direct[module]

    def modules(self, entries: Iterable[str], *, recorded: bool = False) -> frozenset[str]:
        """Every module reached from ``entries``, themselves included.

        Args:
            entries: Modules, or packages with :data:`EVERY`.
            recorded: The work records the repositories it asks for: those :data:`ASKS_ONLY` imports are left out.

        Raises:
            KeyError: If an entry is no module of the package.
        """
        queue = sorted({one for entry in entries for one in self._entry(entry)})
        if unknown := [one for one in queue if one not in self.files]:
            raise KeyError(f"no module {', '.join(unknown)} in {self.root}")
        seen = set(queue)
        while queue:
            module = queue.pop()
            asks = recorded and module in ASKS_ONLY
            for one in self.direct(module):
                if one not in seen and not (asks and one.startswith(REPOSITORIES) and not one.startswith(MACHINERY)):
                    seen.add(one)
                    queue.append(one)
        return frozenset(seen)

    def _entry(self, entry: str) -> list[str]:
        """The modules an entry names: itself, or every one under a package (``package.*``)."""
        if not entry.endswith(EVERY):
            return [entry]
        under = entry.removesuffix(EVERY)
        return [one for one in self.files if one == under or one.startswith(f"{under}.")] or [entry]

    def reached(self, entries: Iterable[str], *, recorded: bool = False) -> frozenset[Path]:
        """Every file reached from ``entries``: the modules, and the override files they name."""
        modules = self.modules(entries, recorded=recorded)
        words = {word for one in modules for word in self._named[one].words}
        data = {path for stem in words & self.overrides.keys() for path in self.overrides[stem]}
        return frozenset({self.files[one] for one in modules} | data)

    def digest(self, *entries: str, recorded: bool = False) -> str:
        """The digest of everything ``entries`` reach (:meth:`modules`), by each file's place and content."""
        key: tuple[bool | str, ...] = (recorded, *sorted(set(entries)))
        if key not in self._digests:
            placed = [name for one in set(entries) if one.endswith(PLACES) for name in self._entry(one.removesuffix(PLACES) + EVERY)]
            reached = self.reached((one for one in entries if not one.endswith(PLACES)), recorded=recorded)
            self._digests[key] = digest_text(*sorted(self._line(one) for one in reached), *sorted(placed))
        return self._digests[key]

    def _line(self, file: Path) -> str:
        if file not in self._lines:
            self._lines[file] = f"{file.relative_to(self.root).as_posix()}={digest_file(file)}"
        return self._lines[file]


def _load(path: Path) -> dict[str, Named]:
    try:
        found: Json = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    held: dict[str, Named] = {}
    for key, one in (found if isinstance(found, dict) else {}).items():
        if isinstance(one, list) and len(one) == 2:
            imports, words = one
            if isinstance(imports, list) and isinstance(words, list):
                held[key] = Named(tuple(map(str, imports)), tuple(map(str, words)))
    return held


def _save(path: Path, held: dict[str, Named]) -> None:
    partial = path.with_name(f"{path.name}.{os.getpid()}.part")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        kept: dict[str, list[tuple[str, ...]]] = {key: [one.imports, one.words] for key, one in held.items()}
        partial.write_text(json.dumps(kept), encoding="utf-8")
        os.replace(partial, path)
    except OSError:
        # Another process holds or replaced it: the next command reads the sources again.
        partial.unlink(missing_ok=True)


_reach: dict[Path, CodeReach] = {}


def package_reach(root: Path = paths.PACKAGE_ROOT) -> CodeReach:
    """The reach of the package under ``root``, read once per process."""
    if root not in _reach:
        _reach[root] = CodeReach(root)
    return _reach[root]
