"""The four comparisons in one report.

Order is inventory first: a section that appeared means the bot is not reading
something the game now ships, and that outranks any number that moved. Then the
data, then the rules, then the art -- roughly most consequential to least.

Each comparison is run against the archive rather than the live tree, so a
version whose bundle Steam overwrote months ago still answers. Where a capture
does not hold what a comparison needs, that comparison says so and names the
command that writes it. It must never come back "no changes"; a comparison that
could not be made and one that found nothing are different answers, and only one
of them is good news.

The four ``render()`` signatures genuinely differ -- one takes a context width,
one takes a field switch -- so they are called out one at a time here rather than
funnelled through a common ``**kwargs``. Task 03 gathers the diffs into one
package and is where a shared shape belongs, if one is wanted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from diff.assets import diff_assets
from diff.data import diff_keyed
from diff.logic import diff_rules
from diff.sections import diff_manifests
from logic.rules import RuleRecord
from store.archive import ArchivedVersion, MissingArtefact
from store.entry import Artefact

#: Per-comparison list limits, matching the individual commands' defaults. They
#: differ on purpose: 994 rules and 17,936 assets do not want the same cut-off.
DATA_LIMIT = 20
LOGIC_LIMIT = 30
LOGIC_CONTEXT = 2
ASSET_LIMIT = 40


@dataclass(frozen=True)
class Comparison:
    """One of the four, or the reason it could not be made."""

    artefact: Artefact
    title: str
    body: str
    #: False when the capture did not hold what this comparison reads.
    made: bool = True
    needs_attention: bool = False


@dataclass
class Changelog:
    """What one patch did, as far as the archive can say."""

    old: ArchivedVersion
    new: ArchivedVersion
    comparisons: list[Comparison] = field(default_factory=list)

    @property
    def needs_attention(self) -> bool:
        return any(one.needs_attention for one in self.comparisons)

    @property
    def incomplete(self) -> list[Comparison]:
        return [one for one in self.comparisons if not one.made]

    def heading(self) -> str:
        return f"{self.old.label} -> {self.new.label}"

    def provenance(self) -> list[str]:
        return [
            f"{version.label:<8} {version.entry.short_hash}  "
            f"steam {version.entry.steam_build or '-':<10} "
            f"captured {version.entry.captured}"
            for version in (self.old, self.new)
        ]

    def render(self) -> str:
        lines = [f"Changelog: {self.heading()}", ""]
        lines.extend(f"  {row}" for row in self.provenance())
        lines.append("")
        for one in self.comparisons:
            lines.append("=" * 72)
            lines.append(one.title)
            lines.append("=" * 72)
            lines.append("")
            lines.append(one.body)
            lines.append("")
        if self.incomplete:
            lines.append(
                f"{len(self.incomplete)} of {len(self.comparisons)} comparisons "
                f"could not be made -- see above for what produces each."
            )
        return "\n".join(lines)

    def markdown(self) -> str:
        """The same report as a page, for ``docs/changelog/<label>.md``.

        The bodies go in fenced blocks rather than being re-rendered as tables.
        They are already laid out in columns, and a second rendering of the same
        facts is a second thing to keep true.
        """
        lines = [f"# {self.heading()}", ""]
        lines.append(f"Written {datetime.now().isoformat(' ', 'seconds')}.")
        lines.append("")
        lines.append("| Version | Bundle | Steam build | Captured |")
        lines.append("| --- | --- | --- | --- |")
        for version in (self.old, self.new):
            entry = version.entry
            lines.append(
                f"| {entry.label} | `{entry.short_hash}` | "
                f"{entry.steam_build or '--'} | {entry.captured} |"
            )
        lines.append("")
        for one in self.comparisons:
            lines.append(f"## {one.title}")
            lines.append("")
            if not one.made:
                lines.append("Not comparable from the archive.")
                lines.append("")
            lines.append("```")
            lines.append(one.body)
            lines.append("```")
            lines.append("")
        return "\n".join(lines)


def _absent(artefact: Artefact, title: str, error: MissingArtefact) -> Comparison:
    return Comparison(artefact=artefact, title=title, body=str(error), made=False)


def _sections(old: ArchivedVersion, new: ArchivedVersion) -> Comparison:
    title = "1. SECTIONS -- what the bundle gained or lost"
    try:
        result = diff_manifests(old.read(Artefact.MANIFEST), new.read(Artefact.MANIFEST))
    except MissingArtefact as error:
        return _absent(Artefact.MANIFEST, title, error)
    return Comparison(
        artefact=Artefact.MANIFEST,
        title=title,
        body=result.render(),
        needs_attention=result.needs_attention,
    )


def _data(old: ArchivedVersion, new: ArchivedVersion, limit: int) -> Comparison:
    title = "2. DATA -- which rows and fields moved"
    try:
        result = diff_keyed(
            old.read(Artefact.DATA),
            new.read(Artefact.DATA),
            old_version=old.label,
            new_version=new.label,
        )
    except MissingArtefact as error:
        return _absent(Artefact.DATA, title, error)
    return Comparison(
        artefact=Artefact.DATA,
        title=title,
        body=result.render(limit),
        needs_attention=result.needs_attention,
    )


def _formulas(raw: dict[str, Any]) -> dict[str, str]:
    """An archived RULES payload, reduced to plain bodies for the notation diff.

    ``RuleRecord.from_json`` also accepts the bare-string form the archive wrote
    before Task 07, so 1.18 and 1.19's existing captures compare exactly as they
    did before -- they just cannot supply Uses/Reads/Inputs until re-captured.
    """
    return {name: RuleRecord.from_json(value).formula for name, value in raw.items()}


def _logic(old: ArchivedVersion, new: ArchivedVersion, limit: int) -> Comparison:
    title = "3. LOGIC -- which of the game's rules changed"
    try:
        result = diff_rules(
            _formulas(old.read(Artefact.RULES)),
            _formulas(new.read(Artefact.RULES)),
            old_version=old.label,
            new_version=new.label,
        )
    except MissingArtefact as error:
        return _absent(Artefact.RULES, title, error)
    return Comparison(
        artefact=Artefact.RULES,
        title=title,
        body=result.render(limit, LOGIC_CONTEXT),
        needs_attention=result.needs_attention,
    )


def _assets(old: ArchivedVersion, new: ArchivedVersion, limit: int) -> Comparison:
    title = "4. ASSETS -- what art was added, removed or redrawn"
    try:
        result = diff_assets(
            old.read(Artefact.ASSETS),
            new.read(Artefact.ASSETS),
            names=new.asset_names(),
            old_names=old.asset_names(),
            old_version=old.label,
            new_version=new.label,
        )
    except MissingArtefact as error:
        return _absent(Artefact.ASSETS, title, error)
    return Comparison(
        artefact=Artefact.ASSETS,
        title=title,
        body=result.render(limit),
        needs_attention=result.needs_attention,
    )


def build_changelog(
    old: ArchivedVersion,
    new: ArchivedVersion,
    limit: int | None = None,
) -> Changelog:
    """Run all four comparisons over two captures.

    Args:
        old: The earlier capture.
        new: The later one.
        limit: One cut-off for every list, overriding the per-comparison
            defaults. Left alone by default, since the four are tuned to very
            different row counts.
    """
    return Changelog(
        old=old,
        new=new,
        comparisons=[
            _sections(old, new),
            _data(old, new, limit or DATA_LIMIT),
            _logic(old, new, limit or LOGIC_LIMIT),
            _assets(old, new, limit or ASSET_LIMIT),
        ],
    )


def write_markdown(changelog: Changelog, destination: Path) -> Path:
    """Write the report to ``<destination>/<new label>.md``.

    Decision 28: the comparison can always be run again from the archive, but a
    report that only ever reaches the scrollback accumulates nothing.
    """
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / f"{changelog.new.label}.md"
    path.write_text(changelog.markdown(), encoding="utf-8")
    return path
