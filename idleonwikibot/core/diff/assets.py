"""Compare two versions' assets to see what art a patch changed.

New files are easy -- they are the ones that were not there before. The useful
half is the *redrawn* ones, which a filename comparison cannot see at all: an
icon can be repainted without changing its name or even its size. So each asset
carries a content hash, and a file whose hash moved is a file whose picture
moved.

Names come from the catalogue where there is one, because "``2CardsF12`` changed"
is a worse report than "the Owlio card changed".

**Two hashes, two different questions.** ``hash`` covers the bytes
as ``default.pak`` stores them, which is the file; ``imageHash`` covers the
picture they decompress to. A build that recompresses an untouched image at a
different setting moves the first and not the second, and reporting that as a
redraw would put art in a patch report that nobody drew. So a file whose packed
hash moved but whose picture did not is **repacked**, and gets its own bucket
rather than being dropped -- a repack is a real thing the game did, it is just
not a thing an artist did.

Measured on 1.19 to 1.20, the one patch where both sides have hashes: 101 packed
hashes moved and all 101 were genuine redraws. The distinction has caught nothing
yet. It is here for the patch where it does, because without it that report is
wrong in a way no reader could detect.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store import generated_files
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord, AssetRecords


@dataclass(frozen=True, slots=True)
class AssetChange:
    """One asset that moved between versions."""

    id: str
    #: What it depicts, where the catalogue could say.
    name: str | None = None
    old_bytes: int = 0
    new_bytes: int = 0
    #: Content hash either side, where the source recorded one. Neither
    #: `describe()` nor `render()` needs these; the changelog's redrawn-art view
    #: does, to pull the actual bytes through `store.blobs.BlobStore.read` for a
    #: side-by-side comparison.
    old_hash: str | None = None
    new_hash: str | None = None
    #: The picture's own hash either side, where the extraction recorded one. An
    #: older archived manifest has none, so both stay ``None`` and the
    #: comparison falls back to the packed hash alone.
    old_image: str | None = None
    new_image: str | None = None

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
    #: Packed bytes changed, picture did not. The game recompressed a file it did
    #: not redraw; the packed hash alone cannot tell this from a redraw.
    repacked: list[AssetChange] = field(default_factory=list)
    #: Same name, different size, but no hash on one side to confirm with.
    resized: list[AssetChange] = field(default_factory=list)
    #: Assets whose bytes are unchanged. Counted, not listed.
    unchanged: int = 0
    #: True when neither version recorded content hashes.
    hashed: bool = True
    #: True when both sides recorded picture hashes as well as packed ones. False
    #: for any comparison touching a capture whose manifest records no picture
    #: hash, where a repack is indistinguishable from a redraw and is reported
    #: as a redraw --
    #: which is the honest answer, since nothing available can separate them.
    image_hashed: bool = False

    @property
    def needs_attention(self) -> bool:
        return bool(self.added or self.removed or self.redrawn)

    def by_family(self) -> list[tuple[str, int]]:
        """Which families the changes cluster in, busiest first.

        A patch that redraws one card is different from one that redraws every
        card, and the per-file list cannot show that at a glance.
        """
        counts: Counter[str] = Counter()
        # Repacks deliberately excluded: the point of the grouping is to show
        # where an artist has been working, and a recompression is not that.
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
        elif not self.image_hashed:
            lines.append(
                "  Note: no picture hashes on one side, so a file the game merely"
            )
            lines.append(
                "  recompressed cannot be told from one an artist redrew. Both are"
            )
            lines.append("  reported below as REDRAWN.")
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
        if self.image_hashed:
            block("REPACKED (same picture, different bytes)", self.repacked, "size")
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


def load_assets(version: str, sections_root: Path) -> list[AssetRecord]:
    """Read one version's asset list.

    Raises:
        FileNotFoundError: If that version was never extracted.
    """
    path = sections_root / version / "_assets.json"
    if not generated_files.exists(path):
        raise FileNotFoundError(
            f"No asset list for version {version}. Run `extract` for it first: {path}"
        )
    assets: Json = json.loads(generated_files.read_bytes(path))
    return AssetRecords.of(assets, f"{version} assets").values


def load_names(version: str, exported_root: Path) -> dict[str, str]:
    """What each asset depicts, from an export if one has been written.

    Absent is fine: the diff still works, it just reads in internal names.
    """
    path = exported_root / version / "list" / "Misc" / "AssetRepo.json"
    if not generated_files.exists(path):
        return {}
    rows = json.loads(generated_files.read_bytes(path))
    return {
        row["path"]: row["displayName"]
        for row in rows
        if isinstance(row, dict) and row.get("displayName")
    }


def diff_assets(
    old: list[AssetRecord],
    new: list[AssetRecord],
    names: dict[str, str] | None = None,
    old_names: dict[str, str] | None = None,
    old_version: str = "old",
    new_version: str = "new",
) -> AssetDiff:
    """Compare two asset lists."""
    names = names or {}
    old_names = old_names or {}
    before = {asset.id: asset for asset in old}
    after = {asset.id: asset for asset in new}

    def named(identifier: str) -> str | None:
        return names.get(identifier) or old_names.get(identifier)

    result = AssetDiff(
        old_version=old_version,
        new_version=new_version,
        hashed=any(a.hashed for a in old) and any(a.hashed for a in new),
        image_hashed=any(a.image_hashed for a in old) and any(a.image_hashed for a in new),
    )
    result.added = [
        AssetChange(
            i, named(i), 0, after[i].bytes, new_hash=after[i].hash
        )
        for i in sorted(set(after) - set(before))
    ]
    result.removed = [
        AssetChange(
            i, named(i), before[i].bytes, 0, old_hash=before[i].hash
        )
        for i in sorted(set(before) - set(after))
    ]

    for identifier in sorted(set(before) & set(after)):
        was, now = before[identifier], after[identifier]
        change = AssetChange(
            identifier,
            named(identifier),
            was.bytes,
            now.bytes,
            old_hash=was.hash,
            new_hash=now.hash,
            old_image=was.image_hash,
            new_image=now.image_hash,
        )
        bucket = _bucket(result, change, was, now)
        if bucket is None:
            result.unchanged += 1
        else:
            bucket.append(change)
    return result


def _bucket(
    result: AssetDiff, change: AssetChange, was: AssetRecord, now: AssetRecord
) -> list[AssetChange] | None:
    """Which list one surviving asset belongs in, or None for unchanged.

    The order of these questions is the whole point, and each one is a lesson
    that cost something:

    * **Content hashes first.** A redrawn icon keeps its name and very often its
      byte count, so comparing sizes alone reported nothing had changed.
    * **Equal packed hashes mean unchanged**, even when the size moved.
    * **A changed packed hash with an unchanged image hash is a repack**, not a
      redraw. The pak's compression is not stable between builds, so this bucket
      is what stops a patch reporting thousands of identical pictures as new
      art, and is why both hashes are kept.
    * **Size only when there are no hashes at all**, which is the older captures.
      It is the weakest test available and is used only when nothing better is.
    """
    if change.old_hash and change.new_hash:
        if change.old_hash == change.new_hash:
            return None
        if (
            change.old_image
            and change.new_image
            and change.old_image == change.new_image
        ):
            return result.repacked
        return result.redrawn
    if was.bytes != now.bytes:
        return result.resized
    return None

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
