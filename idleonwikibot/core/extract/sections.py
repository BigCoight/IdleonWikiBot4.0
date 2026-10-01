"""Evaluate a bundle's zero-argument data functions into one JSON file each.

This is the section pass: for every candidate definition, run the evaluator and
either write its JSON, record it as empty, or record why it failed. Nothing here
writes ``_manifest.json`` or knows about assets or resources -- assembling those
into one report is :mod:`extract.runner`'s job once every pass has reported in.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from tree_sitter import Tree

from idleonwikibot.core.extract.errors import ExtractionError
from idleonwikibot.core.extract.evaluate import Evaluator
from idleonwikibot.core.extract.locate import (
    Definition,
    find_definitions,
    find_module_aliases,
    find_module_constants,
)
from idleonwikibot.core.extract.old_exporter import find_map_reserved
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.shims import registry_collectors
from idleonwikibot.core.extract.values import MapReserved, to_json

# Sections whose body is a single `make` function registering many definitions.
# Addressed by script name because the minifier renames the module alias each build.
MAKE_FUNCTION = "make"


class Extractor:
    """Evaluates the data sections of one parsed bundle."""

    def __init__(self, tree: Tree) -> None:
        self.tree = tree
        self.definitions = find_definitions(tree)
        self.aliases = find_module_aliases(tree)
        self._constant_nodes = find_module_constants(tree)
        self._constant_cache: dict[str, dict[str, Any]] = {}
        #: `__map_reserved`'s name in a bundle from the older exporter; None
        #: for an `N.js`, whose scope then holds nothing extra.
        self.map_reserved = find_map_reserved(tree)

    def module_of(self, definition: Definition) -> str | None:
        return self.aliases.get(definition.owner)

    def scope_for(self, owner: str) -> dict[str, Any]:
        """Build the starting scope for a section defined on ``owner``.

        The module object is bound to its own evaluated constants, so references
        such as ``G.MONSTER_TYPE`` resolve. Constants that cannot be evaluated are
        left out rather than aborting: they only matter to sections that use them,
        and those will fail loudly on their own.
        """
        if owner not in self._constant_cache:
            resolved: dict[str, Any] = {}
            for name, node in self._constant_nodes.get(owner, {}).items():
                try:
                    resolved[name] = Evaluator(section=owner).evaluate(node)
                except (ExtractionError, ValueError, TypeError, KeyError, IndexError):
                    continue
            self._constant_cache[owner] = resolved
        scope: dict[str, Any] = {owner: dict(self._constant_cache[owner])}
        if self.map_reserved is not None and self.map_reserved != owner:
            scope[self.map_reserved] = MapReserved()
        return scope

    def evaluate(self, definition: Definition) -> Any:
        """Evaluate one definition, returning its data.

        A ``make`` function returns nothing useful; its value is whatever the
        collectors gathered while it ran.
        """
        registry, collectors = registry_collectors()
        evaluator = Evaluator(
            scope=self.scope_for(definition.owner),
            collectors=collectors,
            section=self.module_of(definition) or definition.name,
        )
        returned = evaluator.run_body(definition.body)
        if len(registry):
            return registry.as_json()
        return to_json(returned)

    def section_name(self, definition: Definition) -> str:
        """The filename a definition's data is written under."""
        module = self.module_of(definition)
        if definition.name == MAKE_FUNCTION and module:
            return module
        return definition.name

    def candidates(self) -> list[Definition]:
        """Every definition that could plausibly be data: zero arguments."""
        return [
            definition for definition in self.definitions if definition.is_data_function
        ]


def _is_empty(value: Any) -> bool:
    return value is None or value == [] or value == {} or value == ""


def _count(value: Any) -> int:
    return len(value) if isinstance(value, (list, dict)) else 1


def safe_filename(name: str) -> str:
    """A section name, made safe to use as a filename.

    Not underscore-prefixed: :func:`extract.runner.load_section` needs it too,
    to read a section back under the same name it was written under.
    """
    return name.replace("/", "_").replace("\\", "_").replace(":", "_")


def section_pass(
    extractor: Extractor, destination: Path, indent: int
) -> list[SectionResult]:
    """Evaluate every candidate definition and write its JSON to ``destination``."""
    seen: dict[str, int] = {}
    results: list[SectionResult] = []

    for definition in extractor.candidates():
        module = extractor.module_of(definition)
        name = extractor.section_name(definition)
        try:
            value = extractor.evaluate(definition)
        except (ExtractionError, ValueError, TypeError, KeyError, IndexError) as error:
            results.append(
                SectionResult(
                    name=name,
                    owner=definition.owner,
                    module=module,
                    offset=definition.offset,
                    status="failed",
                    error=f"{type(error).__name__}: {str(error).splitlines()[0]}",
                )
            )
            continue

        if _is_empty(value):
            results.append(
                SectionResult(
                    name=name,
                    owner=definition.owner,
                    module=module,
                    offset=definition.offset,
                    status="empty",
                )
            )
            continue

        # The same name is defined on several minified modules; keep both rather
        # than letting one silently overwrite the other.
        seen[name] = seen.get(name, 0) + 1
        filename = name if seen[name] == 1 else f"{name}~{seen[name]}"
        path = destination / f"{safe_filename(filename)}.json"
        path.write_text(
            json.dumps(value, indent=indent, ensure_ascii=False), encoding="utf-8"
        )
        results.append(
            SectionResult(
                name=filename,
                owner=definition.owner,
                module=module,
                offset=definition.offset,
                status="extracted",
                entries=_count(value),
            )
        )
    return results
