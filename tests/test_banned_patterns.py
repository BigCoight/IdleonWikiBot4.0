"""A pattern the package has a helper for may not be written out again.

One table: the pattern, where it may appear (the helper's own module), and the helper
to use, which the failure names. ``EXCEPTIONS`` holds today's cases per file and only
shrinks. A later duplicate that is folded into a helper adds a row here.
"""

from __future__ import annotations

import ast
import tomllib
from pathlib import Path

import pytest

from idleonwikibot.core.tools.checks import habits, scan
from idleonwikibot.paths import PACKAGE_ROOT

pytestmark = pytest.mark.guard

#: (name, regex over the code lines, files where it may appear, the helper to use)
BANNED: tuple[tuple[str, str, tuple[str, ...], str], ...] = (
    (
        "spaced",
        r'\.replace\(\s*"_",\s*" "\s*\)',
        ("models/_core/types.py",),
        "game text: `str(text)` reads it, `spaced(text)` (models/_core/types.py) for underscores only",
    ),
    (
        "figure",
        r"%\.10g|\.10g\}",
        ("core/wiki/numbers.py",),
        "numbers on a page: `numbers.figure(value, digits)` (core/wiki/numbers.py)",
    ),
    (
        "world name",
        r'"(Blunder Hills|Yum Yum Desert|Frostbite Tundra|Hyperion Nebula|Smolderin. Plateau|Spirited Valley|Shimmerfin Deep)"',
        (),
        "a world's name: `places.world_names()` (repos/_core/places.py)",
    ),
    (
        "whole or float",
        r"int\((\w+)\) if \1\.is_integer\(\) else \1",
        ("models/_core/types.py",),
        "a whole number as an int: `whole_or_float(value)` (models/_core/types.py)",
    ),
    (
        "js_round",
        r"def _?js_round\(",
        ("core/extract/evaluate_values.py",),
        "the game's Math.round: `evaluate_values.js_round` (core/extract/evaluate_values.py)",
    ),
    (
        "subject helpers",
        r"def _?(index_number|monster_name|cost_item|tournament_shop_update|readings_of)\(",
        ("core/wiki/files.py", "core/wiki/schedule.py", "repos/enemies/monster_repo.py", "repos/items/item_repo.py"),
        "the library's readers: `files.index_number`, `schedule.readings_of`, `MonsterRepo.name_of`, "
        "`ItemRepo.cost_item`",
    ),
    (
        "generated path by hand",
        r"""/\s*["']generated["']|["']generated["']\s*/|joinpath\([^)]*["']generated["']""",
        ("paths.py",),
        "a generated path: a root in `paths.py` (`GENERATED_ROOT`, `SECTIONS_ROOT`, `EXPORTED_ROOT`, `CACHE_ROOT`, "
        "`generated_of(checkout)`), read through `core/store/generated_files.py`",
    ),
    (
        "generated read by hand",
        r"paths\.reading\(",
        ("paths.py", "core/store/generated_files.py"),
        "a generated file or folder is read through `core/store/generated_files.py`: `read_bytes`, `read_text`, "
        "`read_json`, `exists`, `json_files` for JSON (an older build's is kept compacted), `place` for the rest",
    ),
    (
        "node walk",
        r"def _?every_node\(",
        ("core/extract/nodes.py",),
        "every node of a parse tree: `nodes.every_node(node)` (core/extract/nodes.py)",
    ),
    (
        "game text round trip",
        r"str\(GameText\(|GameText\(str\(",
        (),
        "a value typed as `GameText` where it is read (the model field, or the stored change's field type); never wrap and unwrap it at the use",
    ),
    (
        "game code in a string",
        r"[\"'][^\"'\n]*(CustomLists|OptionsListAccount\[|RandoListo2|RANDOlist|HolesInfo\[|PixelHelperActor\[|_GenINFO\[|DNSM|getGameAttribute|\bHoles\(|\bHoles2\()",
        ("facts/", "core/extract/"),
        "game code is read by a fact; a value a rule needs comes from the rule environment, a save name "
        "(overrides/names/save_indexes/), or `pending(..., why=\"fact: ...\")` in the repository that runs the rule "
        "(context/decisions/subject-pipeline.md)",
    ),
    (
        "rule fed by hand",
        r"\bbindings\s*=|\bextra\s*=\s*\{|\banswer(?:ed|ing)\(",
        ("core/logic/run_rule.py",),
        "a rule reads the build, the save profile and other rules itself; only the page's input is passed "
        "(a declared Rule / Sampled source, context/decisions/subject-pipeline.md)",
    ),
    (
        "rounding or blank fallback outside the writer",
        r"(?<![\w.])round\(|\bor \"\"",
        ("core/wiki/numbers.py", "core/extract/evaluate_values.py", "facts/"),
        "numbers are normalised by the writer (core/wiki/numbers.py), the screen's rounding is `shown=` on the rule; "
        "a value that must exist is a declared requirement, never \"\"",
    ),
    (
        "untyped field read",
        r"\b(?:getattr|hasattr)\(",
        ("facts/",),
        "read the model's typed field; a field a model lacks is added to the model",
    ),
    (
        "Any",
        r"[\[,(:|]\s*Any\b|\bAny\s*[\],|)]|->\s*Any\b|^\s*from typing import .*\bAny\b",
        (),
        "a real type: the model, a Protocol, a TypeVar or a union of the types it holds; never `object`, a cast "
        "or a dict of anything in its place (the maintainer, 2026-10-28: there is no need for Any)",
    ),
    (
        "cast",
        r"\bcast\(",
        (),
        "type the value where it is made; a cast hides a wrong type instead of fixing it",
    ),
    (
        "model built from a dict",
        r"\.model_validate\(",
        ("models/", "repos/_core/combined.py", "repos/_core/repository_facts.py", "core/extract/", "core/wiki/row.py",
         "core/wiki/curves.py"),
        "a game row reaches its model through `from_row`/`from_entry` or a declared section, its positions "
        "declared on the model (`column`, `held`); a value for a typed field is converted by the model's own "
        "types (`number_of`, `whole_of`, `flag_of` in models/_core/plain_values.py); never a dict handed to "
        "`model_validate`, which hides a wrong type from the type checker",
    ),
    (
        "membership by hand",
        r"None if (\w+) is None else [^#]*\bin \1\b",
        ("repos/_core/membership.py",),
        "`Membership` (repos/_core/membership.py): `Membership.of(keys)`, `rando_list_names`/`rando_list_numbers` for a "
        "`RANDOlist` entry, then `holds(key)`/`lacks(key)`, unknown where the build has no such list",
    ),
    (
        "model copied with an update",
        r"\.model_copy\(update=",
        ("models/",),
        "a declared section's `joined=` (a value per row, validated with it) or the model's constructor; "
        "`model_copy(update=...)` skips validation",
    ),
    (
        "override read raw",
        r'(?<![.\w])load\(\s*(?:["\'][a-z_0-9]+["\']|[A-Z][A-Z_0-9]*\s*\))',
        ("repos/_core/overrides/loader.py",),
        "`override_file(<File>)` (repos/_core/overrides/files.py) with the file's model from `models/overrides/`: "
        "its tables typed and checked against the file",
    ),
    (
        "wiki below subjects",
        r"(?i)(?<![a-z_])wiki(?!bot)",
        ("core/", "views/", "subjects/", "overrides/", "reports/", "__init__.py", "__main__.py", "paths.py"),
        "models, repositories and facts hold the game only: a wiki name, picture, template or page is the subject's "
        "or a wiki override's that a subject reads (the maintainer, 2026-10-31), never a model's, a repository's or a fact's, "
        "in code or in docstrings",
    ),
    (
        "game repository in core/wiki",
        r"^\s*(from|import) idleonwikibot\.repos\.(?!_core\b)",
        tuple(
            f"{one.relative_to(PACKAGE_ROOT).as_posix()}/" if one.is_dir() else one.relative_to(PACKAGE_ROOT).as_posix()
            for one in [*PACKAGE_ROOT.iterdir(), *(PACKAGE_ROOT / "core").iterdir()]
            if one.name not in ("core", "wiki", "__pycache__")
        ),
        "core/wiki is the machinery: data read from game repositories for the wiki is a view (views/, shared) or "
        "its subject's (one page's) (context/decisions/subject-pipeline.md, the wiki-side layer)",
    ),
)

#: The files that still hold a banned pattern, with how many times (`banned_pattern_cases.toml`). Only shrinks.
EXCEPTIONS: dict[str, dict[str, int]] = tomllib.loads((Path(__file__).parent / "banned_pattern_cases.toml").read_text(encoding="utf-8"))


def test_no_banned_pattern_beyond_the_listed() -> None:
    wrong: list[str] = []
    for name, pattern, allowed, use in BANNED:
        listed = EXCEPTIONS.get(name, {})
        for rel, count in habits.pattern_hits(pattern, allowed).items():
            if count > listed.get(rel, 0):
                wrong.append(f"{rel}: {name} x{count} -- use {use}")
    assert not wrong, "written out again, a helper exists:\n" + "\n".join(wrong)


@pytest.mark.lists
def test_a_listed_case_that_was_fixed_leaves_the_list() -> None:
    loose: list[str] = []
    for name, pattern, allowed, _use in BANNED:
        found = habits.pattern_hits(pattern, allowed)
        loose += [
            f"{rel}: {name} listed {count}, found {found.get(rel, 0)}"
            for rel, count in EXCEPTIONS.get(name, {}).items()
            if found.get(rel, 0) < count
        ]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)


#: Where a game entry may be assembled before it is validated: the model layer and the declared sections.
ENTRY_HOMES = ("models/", "repos/_core/declared_sections.py")


@pytest.mark.scan
def test_from_entry_is_given_game_data() -> None:
    """``from_entry`` validates game data still in its JSON form. A dict written out in the call is a model made
    from values the code already holds, so it goes through the constructor, which the type checker reads field by
    field; a dict hides a wrong name or type until a row reaches it."""
    wrong = [
        f"{one.rel}:{node.lineno}"
        for one in scan.scan(PACKAGE_ROOT)
        if not one.rel.startswith(ENTRY_HOMES)
        for node in ast.walk(ast.parse(one.path.read_text(encoding="utf-8")))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "from_entry"
        and node.args and isinstance(node.args[0], ast.Dict)
    ]
    assert not wrong, "a model built from a dict written in the call; use its constructor:\n" + "\n".join(wrong)


def test_a_build_that_only_adds_its_rows_is_the_default() -> None:
    """A repository whose build only adds its one declared section's rows writes no build: the base class adds
    them (``row_key`` names the field they are keyed by)."""
    wrong = [
        f"{one.rel}:{node.lineno}"
        for one in scan.scan(PACKAGE_ROOT)
        if one.rel.startswith("repos/") and not one.rel.startswith("repos/_core/")
        for node in ast.walk(ast.parse(one.path.read_text(encoding="utf-8")))
        if isinstance(node, ast.FunctionDef) and node.name == "build" and len(node.body) == 1
        and isinstance(call := node.body[0], ast.Expr) and isinstance(call.value, ast.Call)
        and isinstance(call.value.func, ast.Attribute) and call.value.func.attr == "add_rows"
    ]
    assert not wrong, "a build that only adds its rows; delete it (and set `row_key`):\n" + "\n".join(wrong)
