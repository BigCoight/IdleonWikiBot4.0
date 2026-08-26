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

from idleonwikibot.diff.assets import diff_assets
from idleonwikibot.diff.data import diff_keyed
from idleonwikibot.diff.logic import diff_rules
from idleonwikibot.diff.sections import diff_manifests
from idleonwikibot.logic.rules import RuleRecord
from idleonwikibot.store.archive import ArchivedVersion, MissingArtefact
from idleonwikibot.store.entry import Artefact
from idleonwikibot.store.rederive import read_or_rederive

#: What produced the artefacts a report compared. Printed in every header,
#: because the two answer different questions: at-the-time is "what changed
#: between these builds as we saw them", re-derived is "what changed in the
#: game". A reader who cannot tell which they hold reads our own model changes as
#: the game's, which is the mistake decision 90 came from.
AT_THE_TIME = "at-the-time artefacts, as each capture recorded them"
REDERIVED = "re-derived from the archived bundles with today's code"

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
    #: Which of the two questions this report answers. See :data:`AT_THE_TIME`.
    mode: str = AT_THE_TIME

    @property
    def needs_attention(self) -> bool:
        return any(one.needs_attention for one in self.comparisons)

    @property
    def incomplete(self) -> list[Comparison]:
        return [one for one in self.comparisons if not one.made]

    @property
    def rederived(self) -> bool:
        return self.mode == REDERIVED

    def heading(self) -> str:
        return f"{self.old.label} -> {self.new.label}"

    def format_warning(self) -> str | None:
        """Whether the two captures were written by code of different shapes.

        This is decision 96's entire payoff. Task 09 added two fields to the card
        model after 1.19 was archived, and the next report said ``CardRepo: +1
        ~272`` when the game had changed one card. A format version says the
        shape moved; nothing else here can.
        """
        old, new = self.old.entry.format_version, self.new.entry.format_version
        if old == new or self.rederived:
            return None
        return (
            f"These two captures were written by different shapes of exported "
            f"data -- format version {old} against {new}. Fields our own models "
            f"gained or lost between them will be reported below as though the "
            f"game changed them. Re-derive both sides to compare the game alone:"
            f"\n    python -m idleonwikibot changelog {self.old.label} {self.new.label} "
            f"--rederive"
        )

    def provenance(self) -> list[str]:
        """One line per side saying what is being compared, and how it was made.

        Printed above every changelog, because two captures are only comparable
        if they were produced the same way. The format version and the re-derived
        marker are what say whether they were.
        """
        rows = []
        for version in (self.old, self.new):
            entry = version.entry
            note = ""
            if entry.rederived:
                which = ", ".join(one.value for one in entry.rederived)
                note = f"  [{which} re-derived]"
            rows.append(
                f"{version.label:<8} {entry.short_hash}  "
                f"steam {entry.steam_build or '-':<10} "
                f"captured {entry.captured}  fmt {entry.format_version}{note}"
            )
        return rows

    def render(self) -> str:
        lines = [f"Changelog: {self.heading()}", ""]
        lines.append(f"  compared using {self.mode}")
        lines.extend(f"  {row}" for row in self.provenance())
        lines.append("")
        if (warning := self.format_warning()) is not None:
            lines.append("!! " + warning)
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
        lines.append(f"Compared using **{self.mode}**.")
        lines.append("")
        lines.append("| Version | Bundle | Steam build | Captured | Format | Provenance |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for version in (self.old, self.new):
            entry = version.entry
            derived = (
                ", ".join(f"{one.value} re-derived" for one in entry.rederived)
                or "at capture"
            )
            lines.append(
                f"| {entry.label} | `{entry.short_hash}` | "
                f"{entry.steam_build or '--'} | {entry.captured} | "
                f"{entry.format_version} | {derived} |"
            )
        lines.append("")
        if (warning := self.format_warning()) is not None:
            lines.append(f"> **{warning.splitlines()[0]}**")
            lines.append(">")
            lines.append("> ```")
            for line in warning.splitlines()[1:]:
                lines.append(f"> {line.strip()}")
            lines.append("> ```")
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


def _read(version: ArchivedVersion, artefact: Artefact) -> Any:
    """One artefact, produced from the archived bundle if the capture lacks it.

    The extract-on-demand path, in the one place every comparison already went
    through. A capture that kept its inputs can answer for an artefact it never
    stored; one that kept neither raises :class:`MissingArtefact` naming the
    command that writes it, exactly as before.
    """
    if version.holds(artefact) or version.archive is None:
        return version.read(artefact)
    return read_or_rederive(version.archive, version, artefact)


def _sections(old: ArchivedVersion, new: ArchivedVersion) -> Comparison:
    title = "1. SECTIONS -- what the bundle gained or lost"
    try:
        result = diff_manifests(
            _read(old, Artefact.MANIFEST), _read(new, Artefact.MANIFEST)
        )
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
            _read(old, Artefact.DATA),
            _read(new, Artefact.DATA),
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
            _formulas(_read(old, Artefact.RULES)),
            _formulas(_read(new, Artefact.RULES)),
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
            _read(old, Artefact.ASSETS),
            _read(new, Artefact.ASSETS),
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
    mode: str = AT_THE_TIME,
) -> Changelog:
    """Run all four comparisons over two captures.

    Args:
        old: The earlier capture.
        new: The later one.
        limit: One cut-off for every list, overriding the per-comparison
            defaults. Left alone by default, since the four are tuned to very
            different row counts.
        mode: What produced the artefacts being compared. The caller re-derives
            -- this only records which question the answer belongs to, because
            re-deriving here would make it happen as a side effect of asking.
    """
    return Changelog(
        old=old,
        new=new,
        mode=mode,
        comparisons=[
            _sections(old, new),
            _data(old, new, limit or DATA_LIMIT),
            _logic(old, new, limit or LOGIC_LIMIT),
            _assets(old, new, limit or ASSET_LIMIT),
        ],
    )


def write_markdown(changelog: Changelog, exported_root: Path) -> Path:
    """Write the report to ``<exported_root>/<new label>/changelog.md``.

    Decision 28: the comparison can always be run again from the archive, but a
    report that only ever reaches the scrollback accumulates nothing.

    Beside that build's ``repo/``, ``list/``, ``ts/`` and ``logic/`` rather than
    in a directory of its own, so one capture's output is one directory. Taking
    the export root rather than a changelog root is what makes that true by
    construction: the page cannot be written somewhere the export is not.
    """
    destination = exported_root / changelog.new.label
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / "changelog.md"
    path.write_text(changelog.markdown(), encoding="utf-8")
    return path
