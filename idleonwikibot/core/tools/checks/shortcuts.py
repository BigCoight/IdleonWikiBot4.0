"""The shortcuts a declaration replaces, counted: each names the home of what it found.

Two scans, read from each module's syntax tree (`context/decisions/subject-pipeline.md`,
`context/decisions/rule-environment.md`):

- **subjects** (beyond :mod:`core.tools.checks.subject_shape`): a lookup, a method other than a `Shown`
  row's ``of``, game code in a string, a formula built from strings, rounding or a blank fallback, a
  ``lambda``, a ``pending`` value, an untyped read, and a row model that publishes a row anew;
- **repositories**: a ``build`` that loops and runs a rule (a declared `Rule` or
  `Combined` says it), and a repository of a declared kind that writes its own ``build``;
- **raw sections**, anywhere but the model layer, the extractor and the rule layer: a read of a
  section's JSON, or a narrowing into it, where a declared section gives the repository models;
- **repository text**: game text spaced, cased, trimmed or rewritten in a repository, where the model's
  ``DisplayText`` field or a ``GameTexts`` section reads it;
- **wiki overrides**: a repository or model loading an override filed under ``overrides/wiki/``, how the
  wiki writes something, where a repository gives the game's own.

``health`` prints both totals as ratchets; they only go down.
"""

from __future__ import annotations

import ast
import re
from collections import Counter
from collections.abc import Callable
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.overrides.constants import bot_parameter

#: Where each shortcut's work belongs.
HOMES = {
    "lookup": "a declared Join, or the repository",
    "method": "a declaration; a missing piece goes into the library once, with a test",
    "game code": "the rule fact, run by the rule environment (repos/_core/declared.py)",
    "formula": "the rule, written by the formula writer, as a Mode.PRICED Rule column",
    "rounding": "shown= on the rule, the writer, or a declared requirement",
    "lambda": "order=\"<field>\", where=\"<field>\", or a named library option",
    "pending": "the rule fact, or the repository that runs the rule",
    "untyped read": "the typed field on the repository's model",
    "copied row": "the repository's row, published as it is (a Shown row for a display column)",
    "hand rule": "a declared Rule repository (repos/_core/rule_declaration.py)",
    "declared with a build": "the kind's own build: a declared repository is its declaration alone",
    "hand join": "a declared Join (on a repository or an override file); a check on it is the override's per-build claim",
    "re-keyed rows": "a declared section keyed by row_key: a repository that only adds its section's rows writes no build",
    "number formatting": "the number writer (core/wiki/numbers.py); a repository keeps numbers as numbers",
    "game table": "read from the build (a repository or a fact); a value the game holds is never typed into a table",
    "raw section": "a declared Section, KeyedSection or Value (repos/_core/declared_sections.py): a repository reads models",
    "text by hand": "the model's DisplayText field, or a GameTexts / GameTextsByKey section (models/_core/plain_values.py): "
                    "the model layer reads game text; the wiki side spells it",
    "unit scaling": "the unit's named conversion (models/_core/units.py: Percent.to_fraction); a field's unit is its type",
    "copied fields": "a Combined over the source row (repos/_core/combined.py), its derived values the row's own (derived)",
    "fact lookup": "a declared read of the fact (FactGroups, repos/_core/fact_groups.py), never its dicts picked apart",
    "wiki override": "the subject or core/wiki: an override under overrides/wiki/ is how the wiki writes something, "
                     "and a repository gives the game's own",
}

#: Game code in a string: an indexed list, a game block's call, the game's tables and scratch.
GAME_CODE = re.compile(r"\w\[\d+\]|\b[A-Z]\w*2?\(\"|CustomLists|DNSM|getGameAttribute|OptionsListAccount")
ROUNDING = frozenset({"round", "floor", "ceil"})
LOOKUPS = frozenset({"repo", "get"})
UNTYPED = frozenset({"getattr", "hasattr", "str", "isinstance", "type"})
#: A model read as a dict instead of through its typed fields.
DUMPS = frozenset({"model_dump", "dict"})
#: The kinds a repository is declared as; their build is the library's.
DECLARED_KINDS = frozenset({"PricedRepo", "SteppedRepo", "SummedRepo", "AtRepo", "TestedRepo", "Combined"})
#: Reads of a section's JSON, and the narrowings into it (`core/extract/game_values.py`).
RAW_READS = frozenset({"section", "section_map", "section_list", "section_records"})
NARROWINGS = frozenset({"mapped", "listed", "records", "whole"})
GAME_VALUES = "idleonwikibot.core.extract.game_values"
#: Where JSON is read by design: the extractor, the rule layer, a build's sections and their declarations.
RAW_HOMES = ("core/extract/", "core/logic/", "repos/_core/version.py", "repos/_core/declared_sections.py")
#: The calls that run a rule.
RUNS = frozenset({"run", "at"})
#: The factors a unit is scaled by: a percent, a thousand, seconds and minutes, a day's seconds.
SCALES = bot_parameter(frozenset({60, 100, 1000, 3600, 86400}), why="the factors the unit guard counts: a percent, a thousand, minutes, hours, a day")
#: How many fields read off one row make a copy of it.
COPIED = bot_parameter(3, why="how many fields read straight off one row the copy guard counts as rebuilding it")
#: The one module that converts a unit.
UNITS_HOME = "models/_core/units.py"
#: Game text worked on by hand: the text functions of `models/_core/types.py`, and the string methods.
TEXT_CALLS = frozenset({"despace", "titlecase", "spaced"})
TEXT_METHODS = frozenset({"replace", "strip", "lstrip", "rstrip", "upper", "lower", "title", "capitalize"})
#: The overrides that say how the wiki writes something.
WIKI_OVERRIDES = paths.PACKAGE_ROOT / "overrides" / "wiki"


def _name(node: ast.expr) -> str:
    return node.id if isinstance(node, ast.Name) else node.attr if isinstance(node, ast.Attribute) else ""


def _bases(node: ast.ClassDef) -> set[str]:
    return {_name(base.value if isinstance(base, ast.Subscript) else base) for base in node.bases}


def _string(node: ast.AST) -> bool:
    return isinstance(node, ast.Constant) and isinstance(node.value, str)


def _call(node: ast.Call, found: Counter[str]) -> None:
    called = _name(node.func)
    if isinstance(node.func, ast.Attribute) and called in LOOKUPS:
        found["lookup"] += 1
    elif isinstance(node.func, ast.Attribute) and called == "format":
        found["formula"] += 1
    elif called in ROUNDING:
        found["rounding"] += 1
    elif isinstance(node.func, ast.Name) and called in UNTYPED or isinstance(node.func, ast.Attribute) and called in DUMPS:
        found["untyped read"] += 1
    elif isinstance(node.func, ast.Name) and called == "pending":
        found["pending"] += 1


def _number(node: ast.AST | None) -> bool:
    if isinstance(node, ast.Constant):
        return isinstance(node.value, int | float) and not isinstance(node.value, bool)
    return isinstance(node, ast.Tuple) and bool(node.elts) and all(_number(one) for one in node.elts)


def _hand_table(node: ast.AST) -> bool:
    """A dict typed out by hand whose keys are the game's indexes: two or more entries keyed by numbers."""
    return isinstance(node, ast.Dict) and len(node.keys) >= 2 and all(_number(key) for key in node.keys)


def _expression(node: ast.AST, found: Counter[str]) -> None:
    if isinstance(node, ast.Call):
        _call(node, found)
    elif isinstance(node, ast.Attribute) and node.attr == "by_key":
        found["lookup"] += 1
    elif isinstance(node, ast.Constant) and isinstance(node.value, str) and GAME_CODE.search(node.value):
        found["game code"] += 1
    elif isinstance(node, ast.JoinedStr) or isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add) and (_string(node.left) or _string(node.right)):
        found["formula"] += 1
    elif isinstance(node, ast.BoolOp) and isinstance(node.op, ast.Or) and any(
            isinstance(one, ast.Constant) and one.value in ("", 0) for one in node.values) or isinstance(node, ast.IfExp) and any(
            isinstance(one, ast.Constant) and one.value is None for one in (node.body, node.orelse)):
        found["rounding"] += 1
    elif isinstance(node, ast.Lambda):
        found["lambda"] += 1
    elif _hand_table(node):
        found["game table"] += 1


def subject_shortcuts(source: str) -> Counter[str]:
    """How often a subject module takes a shortcut a declaration replaces, by kind."""
    tree = ast.parse(source)
    found: Counter[str] = Counter()
    classes = [node for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]
    found["copied row"] += sum(1 for node in classes if "Row" in _bases(node))
    shown = {id(item) for node in classes if "Shown" in _bases(node)
             for item in node.body if isinstance(item, ast.FunctionDef) and item.name == "of"}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            found["method"] += id(node) not in shown
        else:
            _expression(node, found)
    return +found


def repository_shortcuts(source: str) -> Counter[str]:
    """How often a repository module runs a rule, joins or re-keys rows by hand, reads a model untyped,
    formats a number, or writes a declared kind's build, by kind."""
    found: Counter[str] = Counter()
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.ClassDef):
            continue
        builds = [item for item in node.body if isinstance(item, ast.FunctionDef) and item.name == "build"]
        if builds and _bases(node) & DECLARED_KINDS:
            found["declared with a build"] += 1
        for build in builds:
            loops = any(isinstance(one, ast.For | ast.comprehension) for one in ast.walk(build))
            runs = any(isinstance(one, ast.Call) and isinstance(one.func, ast.Attribute) and one.func.attr in RUNS
                       for one in ast.walk(build))
            found["hand rule"] += loops and runs
            found["hand join"] += sum(1 for one in ast.walk(build) if isinstance(one, ast.DictComp))
            found["re-keyed rows"] += sum(1 for one in ast.walk(build) if _only_adds(one))
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in UNTYPED - {"str"}:
            found["untyped read"] += 1
        elif isinstance(node, ast.FormattedValue) and node.format_spec is not None:
            found["number formatting"] += 1
    return +found


def _only_adds(node: ast.AST) -> bool:
    """A loop whose body only adds each row under a key it makes: a section's rows re-keyed by hand."""
    if not isinstance(node, ast.For) or len(node.body) != 1:
        return False
    one = node.body[0]
    if not (isinstance(one, ast.Expr) and isinstance(one.value, ast.Call) and isinstance(one.value.func, ast.Attribute)
            and one.value.func.attr == "add"):
        return False
    # Rows passed on as they are: nothing is computed for them, only their key is made.
    return not any(isinstance(inner, ast.Call) for argument in one.value.args for inner in ast.walk(argument))


def table_shortcuts(source: str) -> Counter[str]:
    """How often a module types a table of the game's values by hand."""
    return +Counter({"game table": sum(1 for node in ast.walk(ast.parse(source)) if _hand_table(node))})


def raw_section_reads(source: str) -> Counter[str]:
    """How often a module reads a section's JSON, or narrows into it with the game-value narrowings, itself."""
    tree = ast.parse(source)
    narrowing = {alias.asname or alias.name for node in ast.walk(tree)
                 if isinstance(node, ast.ImportFrom) and node.module == GAME_VALUES
                 for alias in node.names if alias.name in NARROWINGS}
    count = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Call) and (
        isinstance(node.func, ast.Attribute) and node.func.attr in RAW_READS
        or isinstance(node.func, ast.Name) and node.func.id in narrowing))
    return +Counter({"raw section": count})


def text_by_hand(source: str) -> Counter[str]:
    """How often a module spaces, cases, trims or rewrites text itself."""
    count = sum(1 for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Call) and (
        isinstance(node.func, ast.Name) and node.func.id in TEXT_CALLS
        or isinstance(node.func, ast.Attribute) and node.func.attr in TEXT_METHODS))
    return +Counter({"text by hand": count})


def wiki_override_loads(source: str) -> Counter[str]:
    """How often a module loads an override filed under ``overrides/wiki/``."""
    count = sum(1 for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name) and node.func.id == "load"
                and node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)
                and _wiki_override(node.args[0].value))
    return +Counter({"wiki override": count})


def _wiki_override(name: str) -> bool:
    return (WIKI_OVERRIDES / f"{name}.toml").is_file() or (WIKI_OVERRIDES / name).is_dir()


def scan_repository_text(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every repository module's text worked on by hand, by its path under the package; the library's own
    module aside (override files, places and names, not game text)."""
    found = _scan(package or paths.PACKAGE_ROOT, "repos", text_by_hand)
    return {path: kinds for path, kinds in found.items() if not path.startswith("repos/_core/")}


def scan_wiki_overrides(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every repository and model module's loads of a wiki override, by its path under the package."""
    root = package or paths.PACKAGE_ROOT
    return {path: kinds for folder in ("repos", "models") for path, kinds in _scan(root, folder, wiki_override_loads).items()}


def scan_raw_sections(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every repository, subject and core module's raw section reads, by its path under the package."""
    root = package or paths.PACKAGE_ROOT
    found = {path: kinds for folder in ("repos", "subjects", "core") for path, kinds in _scan(root, folder, raw_section_reads).items()}
    return {path: kinds for path, kinds in found.items() if not path.startswith(RAW_HOMES)}


def hand_rebuilds(source: str) -> Counter[str]:
    """How often a module scales a number by a unit by hand, rebuilds a model field by field from one
    row, or looks into a code fact's dicts inside a repository's build."""
    tree = ast.parse(source)
    found: Counter[str] = Counter()
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Mult, ast.Div, ast.FloorDiv)) and any(
                isinstance(side, ast.Constant) and not isinstance(side.value, bool) and side.value in SCALES
                for side in (node.left, node.right)):
            found["unit scaling"] += 1
        elif isinstance(node, ast.Call) and _copies_fields(node):
            found["copied fields"] += 1
        elif isinstance(node, ast.FunctionDef) and node.name == "build":
            found["fact lookup"] += _fact_lookups(node)
    return +found


def _copies_fields(call: ast.Call) -> bool:
    """Three or more of a call's keywords read straight off one row (``one.tier``, ``one.reward``, ...)."""
    sources = Counter(keyword.value.value.id for keyword in call.keywords
                      if isinstance(keyword.value, ast.Attribute) and isinstance(keyword.value.value, ast.Name)
                      and keyword.value.value.id != "self")
    return any(count >= COPIED for count in sources.values())


def _fact_lookups(build: ast.FunctionDef) -> int:
    """Lookups (``.get``, ``[...]``) on a code fact's record, or on a part of it a build took straight off it
    (``draws = fact.buckets``); a value the build worked out from it (a call's answer) is its own."""
    held: set[str] = set()
    for node in ast.walk(build):
        if isinstance(node, ast.Assign) and _takes_fact(node.value, held):
            held |= {target.id for target in node.targets if isinstance(target, ast.Name)}
    lookups = 0
    for node in ast.walk(build):
        looked = node.func.value if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get"             else node.value if isinstance(node, ast.Subscript) else None
        if looked is not None and any(isinstance(inner, ast.Name) and inner.id in held for inner in ast.walk(looked)):
            lookups += 1
    return lookups


def _takes_fact(value: ast.expr, held: set[str]) -> bool:
    """Whether ``value`` is a fact's record, or a part of one taken without working anything out."""
    calls = [one for one in ast.walk(value) if isinstance(one, ast.Call)]
    if any(isinstance(one.func, ast.Attribute) and one.func.attr == "fact" for one in calls):
        return True
    taken = all(isinstance(one.func, ast.Attribute) and one.func.attr == "get" for one in calls)
    return taken and any(isinstance(one, ast.Name) and one.id in held for one in ast.walk(value))


def scan_hand_rebuilds(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every repository, model and subject module's unit scalings, field-by-field copies and fact lookups by
    hand, by its path under the package; the unit types' own module aside."""
    root = package or paths.PACKAGE_ROOT
    found = {path: kinds for folder in ("repos", "models", "subjects") for path, kinds in _scan(root, folder, hand_rebuilds).items()}
    return {path: kinds for path, kinds in found.items() if path != UNITS_HOME}


def scan_subjects(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every subject module's shortcuts, by its path under the package."""
    return _scan(package or paths.PACKAGE_ROOT, "subjects", subject_shortcuts)


def scan_repositories(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every repository module's hand-run rules, by its path under the package; the kinds' own module aside."""
    found = _scan(package or paths.PACKAGE_ROOT, "repos", lambda source: repository_shortcuts(source) + table_shortcuts(source))
    return {path: kinds for path, kinds in found.items() if not path.startswith("repos/_core/")}


def scan_views(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every wiki-side view module's shortcuts, held to a repository's: joins, re-keying, untyped reads, formatting, tables."""
    return _scan(package or paths.PACKAGE_ROOT, "views", lambda source: repository_shortcuts(source) + table_shortcuts(source))


def scan_models(package: Path | None = None) -> dict[str, Counter[str]]:
    """Every model module's hand-typed game tables, by its path under the package."""
    return _scan(package or paths.PACKAGE_ROOT, "models", table_shortcuts)


#: Each scan made this run, by its package, folder and reader: the files do not change while the guards read them.
_SCANNED: dict[tuple[Path, str, str], dict[str, Counter[str]]] = {}


def _scan(package: Path, folder: str, read: Callable[[str], Counter[str]]) -> dict[str, Counter[str]]:
    """Each module's kinds under ``folder``, as ``read`` counts them; scanned once a run."""
    key = (package, folder, read.__qualname__)
    if key not in _SCANNED:
        _SCANNED[key] = _scanned(package, folder, read)
    return _SCANNED[key]


def _scanned(package: Path, folder: str, read: Callable[[str], Counter[str]]) -> dict[str, Counter[str]]:
    out: dict[str, Counter[str]] = {}
    for file in sorted((package / folder).rglob("*.py")):
        found = read(file.read_text(encoding="utf-8"))
        if found:
            out[file.relative_to(package).as_posix()] = found
    return out


def totals(package: Path | None = None) -> dict[str, int]:
    """The two ratchets: subject shortcuts and repository shortcuts."""
    return {
        "subject_shortcuts": sum(sum(one.values()) for one in scan_subjects(package).values()),
        "hand_rules": sum(sum(one.values()) for one in scan_repositories(package).values()),
    }
