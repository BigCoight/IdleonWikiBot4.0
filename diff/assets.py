"""Compare two versions' assets to see what art a patch changed.

New files are easy -- they are the ones that were not there before. The useful
half is the *redrawn* ones, which a filename comparison cannot see at all: an
icon can be repainted without changing its name or even its size. So each asset
carries a content hash, and a file whose hash moved is a file whose picture
moved.

Names come from the catalogue where there is one, because "``2CardsF12`` changed"
is a worse report than "the Owlio card changed".
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True, slots=True)
class AssetChange:
    """One asset that moved between versions."""

    id: str
    #: What it depicts, where the catalogue could say.
    name: str | None = None
    old_bytes: int = 0
    new_bytes: int = 0
    #: Content hash either side, where the source recorded one. Neither
    #: `describe()` nor `render()` ever needed these, so they were not kept
    #: before -- Task 07's changelog view does, to pull the actual bytes through
    #: `store.blobs.BlobStore.read` for a side-by-side redrawn-art comparison.
    old_hash: str | None = None
    new_hash: str | None = None

    @property
    def size_change(self) -> int:
        return self.new_bytes - self.old_bytes

    def describe(self) -> str:
        label = f"{self.id}"
        if self.name:
            label += f"  ({self.name})"
        return label


@dataclass
class AssetDiff:
    """What changed between two versions' packaged assets."""

    old_version: str
    new_version: str
    added: list[AssetChange] = field(default_factory=list)
    removed: list[AssetChange] = field(default_factory=list)
    redrawn: list[AssetChange] = field(default_factory=list)
    #: Same name, different size, but no hash on one side to confirm with.
    resized: list[AssetChange] = field(default_factory=list)
    #: Assets whose bytes are unchanged. Counted, not listed.
    unchanged: int = 0
    #: True when neither version recorded content hashes.
    hashed: bool = True

    @property
    def needs_attention(self) -> bool:
        return bool(self.added or self.removed or self.redrawn)

    def by_family(self) -> list[tuple[str, int]]:
        """Which families the changes cluster in, busiest first.

        A patch that redraws one card is different from one that redraws every
        card, and the per-file list cannot show that at a glance.
        """
        counts: Counter[str] = Counter()
        for change in (*self.added, *self.removed, *self.redrawn):
            counts[_family(change.id)] += 1
        return counts.most_common()

    def render(self, limit: int = 40) -> str:
        lines = [f"Assets: {self.old_version} -> {self.new_version}", ""]
        if not self.hashed:
            lines.append(
                "  Note: no content hashes on one side, so redrawn art cannot be"
            )
            lines.append("  detected -- only files that appeared, vanished or resized.")
            lines.append("")

        def block(title: str, rows: list[AssetChange], suffix: str = "") -> None:
            lines.append(f"{title} ({len(rows)})")
            if not rows:
                lines.append("    none")
            for change in rows[:limit]:
                extra = ""
                if suffix == "size" and change.size_change:
                    extra = f"  [{change.old_bytes:,} -> {change.new_bytes:,} bytes]"
                lines.append(f"    {change.describe()}{extra}")
            if len(rows) > limit:
                lines.append(f"    ... and {len(rows) - limit} more")
            lines.append("")

        block("NEW art", self.added)
        block("REMOVED art", self.removed)
        block("REDRAWN", self.redrawn, "size")
        block("RESIZED (no hash to confirm)", self.resized, "size")

        families = [row for row in self.by_family() if row[1] > 1]
        lines.append(f"CHANGES BY FAMILY ({len(families)})")
        if not families:
            lines.append("    none")
        for family, count in families[:limit]:
            lines.append(f"    {family:<28} {count}")
        lines.append("")
        lines.append(f"unchanged: {self.unchanged}")
        return "\n".join(lines)


def _family(identifier: str) -> str:
    """The asset's family, for grouping: its folder plus its name without digits."""
    name = identifier.rsplit("/", 1)[-1].rsplit(".", 1)[0]
    return name.rstrip("0123456789") or name


def load_assets(version: str, sections_root: Path) -> list[dict[str, Any]]:
    """Read one version's asset list.

    Raises:
        FileNotFoundError: If that version was never extracted.
    """
    path = sections_root / version / "_assets.json"
    if not path.is_file():
        raise FileNotFoundError(
            f"No asset list for version {version}. Run `extract` for it first: {path}"
        )
    assets: list[dict[str, Any]] = json.loads(path.read_text(encoding="utf-8"))
    return assets


def load_names(version: str, exported_root: Path) -> dict[str, str]:
    """What each asset depicts, from an export if one has been written.

    Absent is fine: the diff still works, it just reads in internal names.
    """
    path = exported_root / version / "list" / "Misc" / "AssetRepo.json"
    if not path.is_file():
        return {}
    rows = json.loads(path.read_text(encoding="utf-8"))
    return {
        row["path"]: row["displayName"]
        for row in rows
        if isinstance(row, dict) and row.get("displayName")
    }


def diff_assets(
    old: list[dict[str, Any]],
    new: list[dict[str, Any]],
    names: dict[str, str] | None = None,
    old_names: dict[str, str] | None = None,
    old_version: str = "old",
    new_version: str = "new",
) -> AssetDiff:
    """Compare two asset lists."""
    names = names or {}
    old_names = old_names or {}
    before = {asset["id"]: asset for asset in old}
    after = {asset["id"]: asset for asset in new}

    def named(identifier: str) -> str | None:
        return names.get(identifier) or old_names.get(identifier)

    result = AssetDiff(
        old_version=old_version,
        new_version=new_version,
        hashed=any("hash" in a for a in old) and any("hash" in a for a in new),
    )
    result.added = [
        AssetChange(
            i, named(i), 0, after[i].get("bytes", 0), new_hash=after[i].get("hash")
        )
        for i in sorted(set(after) - set(before))
    ]
    result.removed = [
        AssetChange(
            i, named(i), before[i].get("bytes", 0), 0, old_hash=before[i].get("hash")
        )
        for i in sorted(set(before) - set(after))
    ]

    for identifier in sorted(set(before) & set(after)):
        was, now = before[identifier], after[identifier]
        old_hash, new_hash = was.get("hash"), now.get("hash")
        change = AssetChange(
            identifier,
            named(identifier),
            was.get("bytes", 0),
            now.get("bytes", 0),
            old_hash=old_hash,
            new_hash=new_hash,
        )
        if old_hash and new_hash:
            if old_hash == new_hash:
                result.unchanged += 1
            else:
                result.redrawn.append(change)
        elif was.get("bytes") != now.get("bytes"):
            result.resized.append(change)
        else:
            result.unchanged += 1
    return result


def diff_asset_versions(
    old_version: str,
    new_version: str,
    sections_root: Path,
    exported_root: Path | None = None,
) -> AssetDiff:
    """Load both versions' assets and compare them."""
    exported_root = exported_root or sections_root.parent / "exported"
    return diff_assets(
        load_assets(old_version, sections_root),
        load_assets(new_version, sections_root),
        names=load_names(new_version, exported_root),
        old_names=load_names(old_version, exported_root),
        old_version=old_version,
        new_version=new_version,
    )
