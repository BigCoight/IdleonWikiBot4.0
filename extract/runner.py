"""Turn a game bundle into one JSON file per data section.

This is the whole of stage one: read ``N.js``, evaluate everything in it that is
data, and write the results to ``sections/<version>/``. Nothing downstream ever
sees JavaScript again -- repositories read plain JSON, which makes them testable
against a fixture instead of against a 36 MB bundle.

Alongside the sections it writes ``_manifest.json``, an inventory of *every*
zero-argument function found, including the ones that could not be evaluated and
why. That inventory is what powers the patch-day report: comparing two manifests
shows which sections appeared, vanished, or started failing.
"""

from __future__ import annotations

import hashlib
import json
import struct
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from tree_sitter import Tree

from extract.errors import ExtractionError
from extract.evaluate import Evaluator
from extract.locate import (
    Definition,
    find_definitions,
    find_module_aliases,
    find_module_constants,
    parse,
)
from extract.pak import RESOURCES, SCENES, Pak, resource_table, scene_table
from extract.shims import registry_collectors
from extract.source import BundleSource
from extract.values import to_json

# Sections whose body is a single `make` function registering many definitions.
# Addressed by script name because the minifier renames the module alias each build.
MAKE_FUNCTION = "make"


@dataclass
class SectionResult:
    """What happened to one candidate section."""

    name: str
    owner: str
    module: str | None
    offset: int
    status: str  # "extracted" | "empty" | "failed"
    entries: int = 0
    error: str | None = None


@dataclass
class ExtractionReport:
    """Summary of one extraction run."""

    version: str
    source: str
    total_definitions: int
    candidates: int
    extracted: int
    empty: int
    failed: int
    #: Provenance, so two extractions can be shown to come from the same bundle.
    sha256: str | None = None
    build_id: str | None = None
    sections: list[SectionResult] = field(default_factory=list)

    def to_json(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["sections"] = sorted(
            (asdict(section) for section in self.sections),
            key=lambda section: section["name"],
        )
        return payload


class Extractor:
    """Evaluates the data sections of one parsed bundle."""

    def __init__(self, tree: Tree) -> None:
        self.tree = tree
        self.definitions = find_definitions(tree)
        self.aliases = find_module_aliases(tree)
        self._constant_nodes = find_module_constants(tree)
        self._constant_cache: dict[str, dict[str, Any]] = {}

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
        return {owner: dict(self._constant_cache[owner])}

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


def _safe_filename(name: str) -> str:
    return name.replace("/", "_").replace("\\", "_").replace(":", "_")


def extract_bundle(
    bundle: Path | BundleSource,
    version: str,
    output_root: Path,
    indent: int = 1,
    pak: Pak | None = None,
) -> ExtractionReport:
    """Extract every data section from ``bundle`` into ``output_root/<version>``.

    Args:
        bundle: The game's ``N.js`` as a path, or a :class:`BundleSource` read
            from the Steam install. Formatting is irrelevant -- the shipped bundle
            is fully minified and parses just as well as a prettified copy.
        version: Game version, used as the output directory name.
        output_root: Directory that holds one subdirectory per version.
        indent: JSON indentation for the written sections.
        pak: The packed asset blob beside the bundle. Without it the numbered
            sprites, backgrounds and sounds keep their internal names, because
            the table that names them lives inside it.

    Returns:
        A report naming every section found and what happened to it.
    """
    if isinstance(bundle, Path):
        bundle = BundleSource(
            data=bundle.read_bytes(), origin=str(bundle), sha256=""
        )
    extractor = Extractor(parse(bundle.data))
    destination = output_root / version
    destination.mkdir(parents=True, exist_ok=True)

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
        path = destination / f"{_safe_filename(filename)}.json"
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

    results.extend(_extract_assets(bundle.data, destination, indent, pak))

    report = ExtractionReport(
        version=version,
        source=bundle.origin,
        sha256=bundle.sha256 or None,
        build_id=bundle.build_id,
        total_definitions=len(extractor.definitions),
        candidates=len(extractor.candidates()),
        extracted=sum(1 for r in results if r.status == "extracted"),
        empty=sum(1 for r in results if r.status == "empty"),
        failed=sum(1 for r in results if r.status == "failed"),
        sections=results,
    )
    (destination / "_manifest.json").write_text(
        json.dumps(report.to_json(), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return report


#: The asset manifest is written as a section so that repositories can read it the
#: same way they read everything else. The leading underscore keeps it out of the
#: namespace the game's own section names occupy.
ASSETS_SECTION = "_assets"


#: Stencyl's own table of what the numbered assets are called.
RESOURCES_SECTION = "_resources"


#: Stencyl's own table of what the numbered maps are called.
SCENES_SECTION = "_scenes"


def _extract_assets(
    source: bytes, destination: Path, indent: int, pak: Pak | None
) -> list[SectionResult]:
    """Write the packaged-asset list alongside the data sections.

    Not a data function, so it is not one of the candidates -- but it is a table
    the game ships, and treating it as a section means it appears in the manifest
    and in the patch-day diff like everything else.
    """
    from extract.manifest import read_manifest

    result = SectionResult(
        name=ASSETS_SECTION,
        owner="ManifestResources",
        module=None,
        offset=0,
        status="extracted",
    )
    try:
        assets = read_manifest(source)
    except (ExtractionError, ValueError, KeyError) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return [result]

    # A blob that does not match this manifest would hash the wrong bytes for
    # every asset, and the hashes would look perfectly plausible.
    if pak is not None and not pak.matches(assets):
        pak = None
        result.error = (
            "The packed asset blob does not match this bundle's manifest, so "
            "content hashes and resource names were skipped."
        )

    payload = [
        {
            "id": asset.id,
            "kind": asset.kind,
            "bytes": asset.bytes,
            "preload": asset.preload,
            # A content hash is what makes "this image changed" answerable at all:
            # a size can stay identical across a redraw, and usually does for the
            # small UI icons. Truncated because it only ever gets compared with
            # another one of these, never used as a security claim.
            **({"hash": _digest(asset, pak)} if pak is not None else {}),
            **({"pathGroup": list(asset.path_group)} if asset.path_group else {}),
        }
        for asset in assets
    ]
    (destination / f"{ASSETS_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return [
        result,
        _extract_resources(assets, destination, indent, pak),
        _extract_scenes(assets, destination, indent, pak),
    ]


#: Enough hash to tell two versions of one file apart, and short enough that
#: 17,936 of them do not dominate the file they are written to.
DIGEST_LENGTH = 16


def _digest(asset: Any, pak: Pak) -> str | None:
    """A content hash for one asset, or ``None`` if it is not in the blob.

    Loose files -- the audio, which ships beside the blob rather than inside it
    -- have nothing to hash here, so they compare on size alone.
    """
    if asset.position is None:
        return None
    try:
        return hashlib.sha256(pak.read(asset)).hexdigest()[:DIGEST_LENGTH]
    except ExtractionError:
        return None


def _extract_resources(
    assets: list[Any], destination: Path, indent: int, pak: Pak | None
) -> SectionResult:
    """Write Stencyl's resource table, which names the numbered assets.

    Recorded as a failed section rather than raised when the blob is missing: a
    bundle handed over on its own has no ``default.pak`` beside it, and that
    should cost the numbered names rather than the whole extraction.
    """
    from extract.resources import read_resources

    result = SectionResult(
        name=RESOURCES_SECTION,
        owner="StencylResources",
        module=None,
        offset=0,
        status="extracted",
    )
    if pak is None or not pak.matches(assets):
        result.status = "failed"
        result.error = (
            f"No packed asset blob matching this bundle, so {RESOURCES} could "
            "not be read."
        )
        return result
    try:
        resources = read_resources(resource_table(assets, pak))
    except (ExtractionError, ValueError, KeyError, struct.error) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return result

    payload = [
        {
            "id": resource.id,
            "kind": int(resource.kind),
            "name": resource.name,
            **({"spriteId": resource.sprite_id} if resource.sprite_id is not None else {}),
        }
        for resource in resources
    ]
    (destination / f"{RESOURCES_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return result


def _extract_scenes(
    assets: list[Any], destination: Path, indent: int, pak: Pak | None
) -> SectionResult:
    """Write Stencyl's scene table, which names the numbered maps.

    Failed rather than raised for the same reason as the resource table: a bundle
    handed over without its ``default.pak`` should cost the map names and not the
    whole extraction.
    """
    from extract.scenes import read_scenes

    result = SectionResult(
        name=SCENES_SECTION,
        owner="StencylScenes",
        module=None,
        offset=0,
        status="extracted",
    )
    if pak is None or not pak.matches(assets):
        result.status = "failed"
        result.error = (
            f"No packed asset blob matching this bundle, so {SCENES} could not "
            "be read."
        )
        return result
    try:
        scenes = read_scenes(scene_table(assets, pak))
    except (ExtractionError, ValueError, KeyError, struct.error) as error:
        result.status = "failed"
        result.error = f"{type(error).__name__}: {str(error).splitlines()[0]}"
        return result

    payload = [{"id": scene.id, "name": scene.name} for scene in scenes]
    (destination / f"{SCENES_SECTION}.json").write_text(
        json.dumps(payload, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(payload)
    return result


def load_section(name: str, version: str, output_root: Path) -> Any:
    """Read one extracted section back.

    Raises:
        SectionNotFound: If the section is not present for that version.
    """
    from extract.errors import SectionNotFound

    path = output_root / version / f"{_safe_filename(name)}.json"
    if not path.is_file():
        raise SectionNotFound(name, version)
    return json.loads(path.read_text(encoding="utf-8"))
