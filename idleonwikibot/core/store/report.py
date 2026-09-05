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
funnelled through a common ``**kwargs``. A shared shape belongs in the diff
package, where the comparisons themselves live, if one is wanted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff import changelog, changelog_render
from idleonwikibot.core.diff.assets import AssetDiff, diff_assets
from idleonwikibot.core.diff.data import ExportDiff, diff_keyed
from idleonwikibot.core.diff.logic import LogicDiff, diff_rules
from idleonwikibot.core.diff.sections import SectionDiff, diff_manifests
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.store.archive import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.entry import UNSTAMPED, Artefact
from idleonwikibot.core.store.rederive import read_or_rederive

#: What produced the artefacts a report compared. Printed in every header,
#: because the two answer different questions: at-the-time is "what changed
#: between these builds as we saw them", re-derived is "what changed in the
#: game". A reader who cannot tell which they hold reads this project's own model
#: changes as the game's.
AT_THE_TIME = "at-the-time artefacts, as each capture recorded them"
REDERIVED = "re-derived from the archived bundles with today's code"

def renderer_moved(
    old: ArchivedVersion, new: ArchivedVersion
) -> str | None:
    """Why this pair has to be re-derived, or ``None`` when it does not.

    The archive stores the deciphered logic as **text**, so a change to how a
    rule is written makes every stored rule read as changed. There is no
    at-the-time answer worth printing across such a pair: the older side's text
    was produced by code that no longer exists, and counting differences against
    it measures our own reformatting rather than the game.

    This is deliberately narrower than the shape check. An old *export* is still
    a real record of what we exported, so a shape change is reported and left to
    the reader; an old *rendering* is a record of nothing anybody can still
    reproduce, which is why this one acts.

    Returns:
        A sentence naming both counters, or None when the two agree. An
        unstamped capture -- one written before the counter existed -- never
        agrees, because nobody knows what rendered it and assuming it matches is
        the guess this exists to refuse.
    """
    was, now = old.entry.renderer_version, new.entry.renderer_version
    if was == now and was != UNSTAMPED:
        return None
    if UNSTAMPED in (was, now):
        why = (
            f"{_unstamped(old, new)} what rendered it, so nothing here can say "
            f"the two were written by the same code"
        )
    else:
        why = f"these captures were rendered by different code ({was} against {now})"
    return (
        f"{why}, and the archive stores the rendered text -- so both sides are "
        f"being rebuilt from their archived bundles to compare the game rather "
        f"than our own rewriting"
    )


def _unstamped(old: ArchivedVersion, new: ArchivedVersion) -> str:
    """Which side of the pair predates the renderer counter, named."""
    missing = [
        version.label
        for version in (old, new)
        if version.entry.renderer_version == UNSTAMPED
    ]
    if len(missing) == 2:
        return "neither capture records"
    return f"{missing[0]} does not record"


#: Per-comparison list limits, matching the individual commands' defaults. They
#: differ on purpose: 994 rules and 17,936 assets do not want the same cut-off.
DATA_LIMIT = 20
LOGIC_LIMIT = 30
LOGIC_CONTEXT = 2
ASSET_LIMIT = 40

#: Where the per-repository and per-function pages go, beside the index.
PAGES_DIR = "changelog"


@dataclass(frozen=True)
class Comparison:
    """One of the four, or the reason it could not be made."""

    artefact: Artefact
    title: str
    body: str
    #: False when the capture did not hold what this comparison reads.
    made: bool = True
    needs_attention: bool = False
    #: The comparison itself. Kept rather than recomputed: reading an archived
    #: artefact twice is the slow half of a changelog, and two computations of
    #: one thing can disagree. All four carry it now -- the two that split into
    #: pages always did, and `new/` is a second *view* over the other two rather
    #: than a second answer to what they were asked.
    result: ExportDiff | LogicDiff | SectionDiff | AssetDiff | None = None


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

        This is the format version's entire payoff. Two fields added to the card
        model after a capture was archived make the next report say ``CardRepo:
        +1 ~272`` when the game changed one card. A format version says the shape
        moved; nothing else here can.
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

    def pages(
        self,
        value_limit: int | None = changelog.VALUE_LIMIT,
        names: Names = UNRESOLVED,
    ) -> changelog.PatchPages:
        """This patch split into a page per repository and per logic function.

        Built from the comparisons that were actually made, so a capture that
        could not answer for its data contributes no data pages rather than an
        empty index -- a page that exists says something changed.

        Args:
            value_limit: How much of one value the pages carry, or ``None`` for
                all of it. The default is what a person reads on a screen; a
                caller writing a page somebody else publishes passes ``None``,
                because a value cut on a page is not the value.
        """
        data = self.result(Artefact.DATA)
        logic = self.result(Artefact.RULES)
        return changelog.build(
            data if isinstance(data, ExportDiff) else None,
            logic if isinstance(logic, LogicDiff) else None,
            self.old.label,
            self.new.label,
            value_limit=value_limit,
            names=names,
        )

    def result(
        self, artefact: Artefact
    ) -> ExportDiff | LogicDiff | SectionDiff | AssetDiff | None:
        """One of the four comparisons, or None where it could not be made.

        Public because ``new/`` reads the same four rather than running them
        again: it is a second view over these answers, and if it ever disagrees
        with the changelog the changelog is right and that is a defect.
        """
        for one in self.comparisons:
            if one.artefact is artefact and one.made:
                return one.result
        return None

    def markdown(self) -> str:
        """The index of the written changelog: what changed, and where to read it.

        The four comparisons in order, with the two that split into pages
        reduced to a table of links. Sections and assets stay whole here --
        sections is a short inventory that belongs at the top of a patch, and
        the asset list is one list of art with no natural per-thing page.

        What does stay goes in a fenced block rather than being re-rendered as
        a table. Those bodies are already laid out in columns, and a second
        rendering of the same facts is a second thing to keep true.
        """
        pages = self.pages()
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
            if one.made and one.artefact is Artefact.DATA:
                lines += changelog_render.index_markdown(pages, "data", PAGES_DIR)
                continue
            if one.made and one.artefact is Artefact.RULES:
                lines += changelog_render.index_markdown(pages, "logic", PAGES_DIR)
                continue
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
            _read(old, Artefact.MANIFEST),
            _read(new, Artefact.MANIFEST),
            old_version=old.label,
            new_version=new.label,
        )
    except MissingArtefact as error:
        return _absent(Artefact.MANIFEST, title, error)
    return Comparison(
        artefact=Artefact.MANIFEST,
        title=title,
        body=result.render(),
        needs_attention=result.needs_attention,
        result=result,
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
    pages = changelog.build(result, None, old.label, new.label)
    body = "\n\n".join(
        [
            f"{len(pages.data)} of {pages.repositories} repositories changed",
            *(changelog_render.render_page(page) for page in pages.data[:limit]),
        ]
        if pages.data
        else ["No rows changed in any repository."]
    )
    return Comparison(
        artefact=Artefact.DATA,
        title=title,
        body=body,
        needs_attention=result.needs_attention,
        result=result,
    )


def _formulas(raw: dict[str, Any]) -> dict[str, str]:
    """An archived RULES payload, reduced to plain bodies for the notation diff.

    ``RuleRecord.from_json`` also accepts the bare-string form older captures
    wrote, so those compare exactly as the richer ones do -- they just cannot
    supply Uses/Reads/Inputs until re-captured.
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
        result=result,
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
        result=result,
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


def write_markdown(
    report: Changelog, exported_root: Path, colour: bool = False
) -> Path:
    """Write the report to ``<exported_root>/<new label>/``: an index and pages.

    The comparison can always be run again from the archive, but a report that
    only ever reaches the scrollback accumulates nothing.

    ``changelog.md`` is the index and ``changelog/`` holds a page per repository
    and per logic function, which is the shape the wiki's own patch pages take
    -- ``Changelog/1.19/Items`` is one subject, not a whole build. Both sit
    beside that build's ``repo/``, ``list/``, ``ts/`` and ``logic/``, so one
    capture's output is still one directory. Taking the export root rather than
    a changelog root is what keeps that true by construction: the pages cannot
    be written somewhere the export is not.

    ``colour`` draws each rule in its kinds as well as its marks. Off by
    default: the marking is what this page is for and it lands either way,
    while the colour is a `<span style>` per token that a viewer may strip and
    a person reading the source cannot.

    Returns the index, which is what a caller announces.
    """
    destination = exported_root / report.new.label
    destination.mkdir(parents=True, exist_ok=True)
    index = destination / "changelog.md"
    index.write_text(report.markdown(), encoding="utf-8")

    pages = report.pages()
    directory = destination / PAGES_DIR
    # Last run's pages are cleared rather than left: a repository that stopped
    # changing between two builds must not leave a page behind saying it did.
    for stale in sorted(directory.rglob("*.md")):
        stale.unlink()
    for page in pages.pages:
        folder = directory / page.kind
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{page.slug}.md").write_text(
            changelog_render.page_markdown(page, pages, colour), encoding="utf-8"
        )
    return index
