"""The five comparisons in one report.

Order is inventory first: a section that appeared means the bot is not reading
something the game now ships, and that outranks any number that moved. Then the
data, then the rules, then the art, then the maps -- roughly most consequential
to least. The maps come last because they are the same facts as the data, said
again as a place: `Actors -> NPCs 18 -> X: 273 -> 254` is exact and it is hard
to picture, and a reader who has read the row still wants to see the town.

Each comparison is run against the archive rather than the live tree, so a
version whose bundle Steam overwrote months ago still answers. Where a capture
does not hold what a comparison needs, that comparison says so and names the
command that writes it. It must never come back "no changes"; a comparison that
could not be made and one that found nothing are different answers, and only one
of them is good news.

The ``render()`` signatures genuinely differ -- one takes a context width,
one takes a field switch -- so they are called out one at a time here rather than
funnelled through a common ``**kwargs``. A shared shape belongs in the diff
package, where the comparisons themselves live, if one is wanted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

from idleonwikibot.core.diff import changelog_render
from idleonwikibot.core.diff.assets import AssetDiff, diff_assets
from idleonwikibot.core.diff.changelog.common import VALUE_LIMIT
from idleonwikibot.core.diff.changelog.pages import PatchPages
from idleonwikibot.core.diff.changelog.patch import build
from idleonwikibot.core.diff.data import ExportDiff, diff_keyed
from idleonwikibot.core.diff.logic import LogicDiff, diff_rules
from idleonwikibot.core.diff.sections import SectionDiff, diff_manifests
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.logic.rules import SavedRules
from idleonwikibot.core.store.archived_version import ArchivedVersion, MissingArtefact
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.store.rederive import holding
from idleonwikibot.core.tools.scenes import map_diff

#: What produced the artefacts a report compared. Printed in every header,
#: because the two answer different questions: at-the-time is "what changed
#: between these builds as this project saw them", re-derived is "what changed
#: in the
#: game". A reader who cannot tell which they hold reads this project's own model
#: changes as the game's.
AT_THE_TIME = "at-the-time artefacts, as each capture recorded them"
REDERIVED = "re-derived from the archived bundles with today's code"


#: Per-comparison list limits, matching the individual commands' defaults. They
#: differ on purpose: 994 rules and 17,936 assets do not want the same cut-off.
DATA_LIMIT = 20
LOGIC_LIMIT = 30
LOGIC_CONTEXT = 2
ASSET_LIMIT = 40

#: Where the per-repository and per-function pages go, beside the index.
PAGES_DIR = "changelog"

#: Where a changed map's three pictures go, relative to the index that links
#: them, and the repository the maps comparison reads.
MAP_PICTURES = f"{PAGES_DIR}/maps"

#: How many changed maps are drawn. Every one that changed is named either way;
#: this is only how many are pictured, because a picture is three renders of a
#: whole map and a patch that moved forty of them would take the report with it.
MAPS_LIMIT = 12


@dataclass(frozen=True)
class Comparison:
    """One of the five, or the reason it could not be made."""

    #: Which of a capture's four files this reads. ``None`` for the maps, which
    #: read the export's own `MapLayoutRepo` rather than a file of their own:
    #: a capture keeps the merged export and not the sections, so a comparison
    #: keyed to a fifth artefact would answer for no capture ever taken.
    artefact: Artefact | None
    title: str
    body: str
    #: Whether the body is laid out in columns and belongs in a fenced block.
    #: The maps' is markdown of its own, and fencing it would print the link to
    #: every picture instead of showing it.
    fenced: bool = True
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
        """What this at-the-time comparison will report as the game's, and is not.

        This is the two counters' entire payoff. Two fields added to the card
        model after a capture was archived make the next report say ``CardRepo:
        +1 ~272`` when the game changed one card; a renderer bump makes every
        stored rule read as changed, 247 against a true 20.

        **It says what is wrong and does not point at a command.** A report that
        names its own defect, prints the remedy, and then carries the distorted
        numbers below it is a report whose numbers get read -- which is what put
        1.21's changelog on disk saying exactly that. A comparison is at-the-time
        only because a run asked for it that way, so the reader here has already
        chosen and needs the consequence rather than the instruction.
        """
        if self.rederived:
            return None
        moved = [
            (what, was, now)
            for what, was, now in (
                (
                    "shapes of exported data -- format version",
                    self.old.entry.format_version,
                    self.new.entry.format_version,
                ),
                (
                    "renderings of the logic -- renderer version",
                    self.old.entry.renderer_version,
                    self.new.entry.renderer_version,
                ),
            )
            if was != now
        ]
        if not moved:
            return None
        said = " and by different ".join(
            f"{what} {was} against {now}" for what, was, now in moved
        )
        return (
            f"These two captures were written by different {said}. What our own "
            f"models and renderer gained or lost between them is reported below "
            f"as though the game changed it. This is what changed between these "
            f"builds as we saw them, not what changed in the game."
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
        value_limit: int | None = VALUE_LIMIT,
        names: Names = UNRESOLVED,
    ) -> PatchPages:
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
        return build(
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
            if one.fenced:
                lines.append("```")
                lines.append(one.body)
                lines.append("```")
            else:
                lines.append(one.body)
            lines.append("")
        return "\n".join(lines)


def _absent(artefact: Artefact, title: str, error: MissingArtefact) -> Comparison:
    return Comparison(artefact=artefact, title=title, body=str(error), made=False)


def _holding(version: ArchivedVersion, artefact: Artefact) -> ArchivedVersion:
    """The version that holds one artefact, produced from the archived bundle if the capture lacks it.

    The extract-on-demand path, in the one place every comparison already went
    through. A capture that kept its inputs can answer for an artefact it never
    stored; one that kept neither raises :class:`MissingArtefact` naming the
    command that writes it, exactly as before.
    """
    if version.holds(artefact) or version.archive is None:
        return version
    return holding(version.archive, version, artefact)


def _sections(old: ArchivedVersion, new: ArchivedVersion) -> Comparison:
    title = "1. SECTIONS -- what the bundle gained or lost"
    try:
        result = diff_manifests(
            _holding(old, Artefact.MANIFEST).manifest(),
            _holding(new, Artefact.MANIFEST).manifest(),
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
            _holding(old, Artefact.DATA).data().values,
            _holding(new, Artefact.DATA).data().values,
            old_version=old.label,
            new_version=new.label,
        )
    except MissingArtefact as error:
        return _absent(Artefact.DATA, title, error)
    pages = build(result, None, old.label, new.label)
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


def _formulas(saved: SavedRules) -> dict[str, str]:
    """A capture's saved rules, reduced to plain bodies for the notation diff.

    An older capture's bare formulas compare exactly as the richer ones do -- they
    just cannot supply Uses/Reads/Inputs until re-captured.
    """
    return {name: record.formula for name, record in saved.records.items()}


def _logic(old: ArchivedVersion, new: ArchivedVersion, limit: int) -> Comparison:
    title = "3. LOGIC -- which of the game's rules changed"
    try:
        result = diff_rules(
            _formulas(_holding(old, Artefact.RULES).rules()),
            _formulas(_holding(new, Artefact.RULES).rules()),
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
            _holding(old, Artefact.ASSETS).assets(),
            _holding(new, Artefact.ASSETS).assets(),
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


def _maps(
    old: ArchivedVersion, new: ArchivedVersion, limit: int, pictures: Path | None
) -> Comparison:
    """Which places changed, said in words and -- where it can -- in pictures.

    The rows come from the same export the data comparison reads, so a map is
    here exactly when the changelog has something to say about it, and no
    capture needs an artefact it was never taken with.

    A picture is drawn only where both captures kept the build it would be drawn
    from. **A map is a place, and the question a reader has is what it looks
    like now**, which the coordinates above cannot answer; where the bundle or
    the packed art is gone the words stand alone and this says which is missing
    rather than leaving a reader to wonder where the pictures went.
    """
    title = "5. MAPS -- which places changed, and what they look like now"
    try:
        was = map_diff.from_export(map_diff.maps_repo(_holding(old, Artefact.DATA).data().values))
        now = map_diff.from_export(map_diff.maps_repo(_holding(new, Artefact.DATA).data().values))
    except MissingArtefact as error:
        return Comparison(artefact=None, title=title, body=str(error), made=False)
    if not was or not now:
        return Comparison(
            artefact=None,
            title=title,
            body=(
                f"Neither capture's export holds {map_diff.MAPS_REPO}, so no "
                f"map can be "
                f"compared. It is written by:\n    "
                f"{Artefact.DATA.produced_by(new.label)}"
            ),
            made=False,
        )
    moved = map_diff.changed_rows(was, now)
    changes = _drawn(old, new, moved, limit, pictures)
    return Comparison(
        artefact=None,
        title=title,
        body=map_diff.summary(moved, changes, MAP_PICTURES, len(now)),
        fenced=False,
    )


def _drawn(
    old: ArchivedVersion,
    new: ArchivedVersion,
    moved: dict[str, list[str]],
    limit: int,
    pictures: Path | None,
) -> list[map_diff.Change]:
    """The maps that were drawn, which is none unless both sides can be.

    Drawing reads a whole capture -- its bundle, its resource table and its
    packed art -- so a run that was not asked for pictures, or a pair one side
    of which was archived without its inputs, gets the words alone.
    """
    if pictures is None or not moved:
        return []
    if old.archive is None or not (old.has_bundle and old.has_pak):
        return []
    if new.archive is None or not (new.has_bundle and new.has_pak):
        return []
    return map_diff.draw_changed(
        old.archive, old.entry, new.entry, moved, sorted(moved)[:limit], pictures
    )


def build_changelog(
    old: ArchivedVersion,
    new: ArchivedVersion,
    limit: int | None = None,
    mode: str = AT_THE_TIME,
    pictures: Path | None = None,
) -> Changelog:
    """Run all five comparisons over two captures.

    Args:
        old: The earlier capture.
        new: The later one.
        limit: One cut-off for every list, overriding the per-comparison
            defaults. Left alone by default, since the five are tuned to very
            different row counts.
        mode: What produced the artefacts being compared. The caller re-derives
            -- this only records which question the answer belongs to, because
            re-deriving here would make it happen as a side effect of asking.
        pictures: Where a changed map's three pictures are drawn. ``None`` --
            the default -- names every map that changed and draws none of them,
            which is what a caller that is not writing a report wants: the
            pictures are files, and a comparison that writes files nobody asked
            for is one that cannot be run to answer a question.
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
            _maps(old, new, limit or MAPS_LIMIT, pictures),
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
