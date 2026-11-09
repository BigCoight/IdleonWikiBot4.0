"""Compare two extraction manifests to see what a patch changed.

This answers the patch-day question *what is in the new bundle that the bot does
not yet read?* Because extraction discovers sections rather than being
told about them, a section that appears, vanishes, or starts failing is visible
immediately -- instead of surfacing weeks later as quietly missing data.

Note that this compares the *inventory*, not the data. Comparing the data itself is
the job of the changelog, which works on parsed models.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.models._core.manifest import ExtractionManifest
from idleonwikibot.models._core.plain_values import Document


@dataclass
class SectionDiff:
    """What changed between two versions' section inventories."""

    old_version: str
    new_version: str
    #: Which directory each manifest was extracted into, where that is not the
    #: label the comparison was asked about. A property of the artefact, not the
    #: report's name -- `capture`, `sweep` and re-derivation all extract under
    #: the build's short hash, so `generated/sections/1.20a/_manifest.json`
    #: records itself as `25daf0ee63c5`. That is not a disagreement about the
    #: version; it is the directory saying which run wrote it, and it is
    #: reported so a reader can tell the two apart.
    provenance: tuple[str, str] | None = None
    #: The `sha256` both manifests carry, when it is the same one. Then the two
    #: sides are one build and every count below is zero for a reason that has
    #: nothing to do with the game -- the comparison read the same bytes twice.
    #: Invisible without this: `sections/1.20a` once held the build the sweep
    #: renamed to `1.20b`, so a pair spelled by directory name compared a build
    #: against itself and reported no changes, correctly and uselessly.
    same_build: str | None = None
    #: Section names present in the new manifest and not the old.
    added: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)
    #: Name, and the reason it now fails. A section that stops evaluating is the
    #: most important row here -- it is data silently going missing.
    newly_failing: list[tuple[str, str]] = field(default_factory=list)
    #: Names that failed before and evaluate now, usually because the evaluator
    #: learned something rather than because the game changed.
    newly_working: list[str] = field(default_factory=list)
    #: Name, old entry count, new entry count.
    resized: list[tuple[str, int, int]] = field(default_factory=list)

    @property
    def needs_attention(self) -> bool:
        """True when something appeared or broke that a maintainer should look at."""
        return bool(self.added or self.removed or self.newly_failing)

    def render(self) -> str:
        lines = [f"Sections: {self.old_version} -> {self.new_version}", ""]
        if self.same_build is not None:
            lines.append(
                f"    both manifests carry sha256 {self.same_build[:12]}, so this "
                f"compares one build against itself"
            )
            lines.append("")
        if self.provenance is not None:
            was, now = self.provenance
            # Said out loud rather than dropped: a manifest extracted into a
            # directory that is not the label it lives under means the artefact
            # came from another run, and nothing else here would say so.
            lines.append(
                f"    (the manifests were extracted as {was} and {now})"
            )
            lines.append("")

        def block(title: str, rows: list[str]) -> None:
            lines.append(f"{title} ({len(rows)})")
            if rows:
                lines.extend(f"    {row}" for row in rows)
            else:
                lines.append("    none")
            lines.append("")

        block("NEW sections", self.added)
        block("REMOVED sections", self.removed)
        block(
            "NEWLY FAILING",
            [f"{name}  --  {reason}" for name, reason in self.newly_failing],
        )
        block("NOW WORKING", self.newly_working)
        block(
            "SIZE CHANGED",
            [
                f"{name}: {before} -> {after} entries ({after - before:+d})"
                for name, before, after in self.resized
            ],
        )
        return "\n".join(lines)


def load_manifest(version: str, sections_root: Path) -> ExtractionManifest:
    """One version's extraction manifest, or a message saying how to make it.

    Raises:
        FileNotFoundError: If the version has not been extracted, naming the
            command that would extract it.
    """
    path = sections_root / version / "_manifest.json"
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No manifest for version {version}. Run `extract` for it first: {path}"
        )
    manifest: Json = json.loads(generated_files.read_bytes(path))
    return ExtractionManifest.from_entry(Document.of(manifest, f"{version} manifest").values)


def diff_manifests(
    old: ExtractionManifest,
    new: ExtractionManifest,
    size_threshold: int = 0,
    old_version: str = "old",
    new_version: str = "new",
) -> SectionDiff:
    """Compare two manifests.

    Args:
        old: The earlier version's manifest.
        new: The later version's manifest.
        size_threshold: Only report an entry-count change larger than this.
        old_version: What to call the earlier side. Taken as an argument, like
            the other three comparisons, because a report names the pair it was
            asked about. Reading it out of the manifest instead made
            ``sections-diff 1.20b 1.20c`` print ``1.20a -> 1.20c``: the manifest
            records the directory it was extracted into, never the label, so a
            report titled from it is the right comparison under a name no reader
            could detect was wrong.
        new_version: What to call the later side.
    """
    before = {section.name: section for section in old.sections}
    after = {section.name: section for section in new.sections}
    old_ok, new_ok = old.extracted_sections(), new.extracted_sections()

    recorded = (old.extracted_as, new.extracted_as)
    old_sha, new_sha = old.sha256, new.sha256
    result = SectionDiff(
        old_version=old_version,
        new_version=new_version,
        provenance=recorded if recorded != (old_version, new_version) else None,
        same_build=old_sha if old_sha and old_sha == new_sha else None,
        added=sorted(set(after) - set(before)),
        removed=sorted(set(before) - set(after)),
    )

    for name in sorted(new_ok & old_ok):
        was, now = before[name].entries, after[name].entries
        if abs(now - was) > size_threshold:
            result.resized.append((name, was, now))

    for name in sorted(set(after) & set(before)):
        old_status, new_status = before[name].status, after[name].status
        if old_status == "extracted" and new_status == "failed":
            result.newly_failing.append((name, after[name].error or "unknown"))
        elif old_status == "failed" and new_status == "extracted":
            result.newly_working.append(name)

    return result


def diff_versions(
    old_version: str, new_version: str, sections_root: Path, size_threshold: int = 0
) -> SectionDiff:
    """Load both manifests and compare them."""
    return diff_manifests(
        load_manifest(old_version, sections_root),
        load_manifest(new_version, sections_root),
        size_threshold,
        old_version=old_version,
        new_version=new_version,
    )
