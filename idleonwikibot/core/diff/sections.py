"""Compare two extraction manifests to see what a patch changed.

This answers the patch-day question 3.0 could not: *what is in the new bundle that
the bot does not yet read?* Because extraction discovers sections rather than being
told about them, a section that appears, vanishes, or starts failing is visible
immediately -- instead of surfacing weeks later as quietly missing data.

Note that this compares the *inventory*, not the data. Comparing the data itself is
the job of the changelog, which works on parsed models.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass
class SectionDiff:
    """What changed between two versions' section inventories."""

    old_version: str
    new_version: str
    #: What each manifest records as its own version, where that is not the
    #: label the comparison was asked about. A property of the artefact, not the
    #: report's name -- `generated/sections/1.20a/_manifest.json` records itself
    #: as `25daf0ee63c5`, and a report that reads that as its title says
    #: `25daf0ee63c5 -> 1.20a` for a pair somebody spelled `1.20a 1.20b`.
    provenance: tuple[str, str] | None = None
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
        if self.provenance is not None:
            was, now = self.provenance
            # Said out loud rather than dropped: a manifest recording a version
            # that is not the label it lives under means that directory was
            # extracted under another name, and nothing else here would say so.
            lines.append(
                f"    (the manifests record themselves as {was} and {now})"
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


def load_manifest(version: str, sections_root: Path) -> dict[str, Any]:
    """One version's extraction manifest, or a message saying how to make it.

    Raises:
        FileNotFoundError: If the version has not been extracted, naming the
            command that would extract it.
    """
    path = sections_root / version / "_manifest.json"
    if not path.is_file():
        raise FileNotFoundError(
            f"No manifest for version {version}. Run `extract` for it first: {path}"
        )
    manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return manifest


def diff_manifests(
    old: dict[str, Any],
    new: dict[str, Any],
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
            asked about -- reading it out of ``old["version"]`` made
            ``sections-diff 1.20b 1.20c`` print ``1.20a -> 1.20c``, which is the
            right comparison under a name no reader could detect was wrong.
        new_version: What to call the later side.
    """
    before = {section["name"]: section for section in old["sections"]}
    after = {section["name"]: section for section in new["sections"]}

    def extracted(index: dict[str, Any]) -> set[str]:
        return {
            name
            for name, section in index.items()
            if section["status"] == "extracted"
        }

    old_ok = extracted(before)
    new_ok = extracted(after)

    recorded = (str(old.get("version", "")), str(new.get("version", "")))
    result = SectionDiff(
        old_version=old_version,
        new_version=new_version,
        provenance=recorded if recorded != (old_version, new_version) else None,
        added=sorted(set(after) - set(before)),
        removed=sorted(set(before) - set(after)),
    )

    for name in sorted(new_ok & old_ok):
        was, now = before[name]["entries"], after[name]["entries"]
        if abs(now - was) > size_threshold:
            result.resized.append((name, was, now))

    for name in sorted(set(after) & set(before)):
        old_status, new_status = before[name]["status"], after[name]["status"]
        if old_status == "extracted" and new_status == "failed":
            result.newly_failing.append((name, after[name]["error"] or "unknown"))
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
