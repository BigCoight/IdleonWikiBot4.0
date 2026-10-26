"""The changelog views: the index of two builds, one page of it, and the colour key of its marked rules."""

from __future__ import annotations

from dataclasses import dataclass, field

from idleonwikibot.core.app.views.common import (
    AssetPreview,
    _section_destination,
    picker_versions,
)
from idleonwikibot.core.app.views.comparison import kept_comparison
from idleonwikibot.core.diff.assets import AssetDiff
from idleonwikibot.core.diff.changelog.pages import Page, PatchPages
from idleonwikibot.core.diff.presentation.words import words
from idleonwikibot.core.diff.whole import MarkedRow
from idleonwikibot.core.logic.highlight import Destination, Kind, classify, cut, to_app
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.report import REDERIVED, Changelog


@dataclass(frozen=True, slots=True)
class ChangelogContext:
    changelog: Changelog
    #: None when the capture pair has no comparable asset list.
    asset_diff: AssetDiff | None
    asset_previews: list[AssetPreview]
    versions: list[VersionEntry]
    #: The patch split into a page per repository and per logic function. The
    #: index lists them; `/changelog/<kind>/<slug>` serves one.
    pages: PatchPages


#: Entities in one column before they all start folded. A column of ten open
#: cards is a page a reader takes in; `AssetRepo` brings 79 new rows to one
#: column and `ArmoryUpgradeRepo` 29 changed ones, and open, either of those is
#: a wall with no shape. A folded card still says how many fields are in it, so
#: nothing is hidden by folding -- only unopened.
OPEN_UNDER = 10


@dataclass(frozen=True, slots=True)
class PageContext:
    """One repository's or one function's own page."""

    page: Page
    pages: PatchPages
    old_label: str
    new_label: str
    #: Which of the two questions this page's numbers answer. See
    #: :data:`store.report.AT_THE_TIME`. On the page, because a repository page
    #: is linked from elsewhere and read on its own.
    mode: str

    @property
    def rederived(self) -> bool:
        return self.mode == REDERIVED
    #: Rule name -> that rule, marked *and* drawn in its kinds. Built on the
    #: server, because a second classifier in the page's script would disagree
    #: with this one about what a token is and nothing would fail when it did.
    #: Empty for a repository page, which has no rules on it.
    marked: dict[str, str] = field(default_factory=dict)
    #: See :data:`OPEN_UNDER`. On the context rather than in the template so a
    #: test can state the rule instead of reading it out of markup.
    open_under: int = OPEN_UNDER


def changelog_context(
    archive: Archive, old_label: str | None, new_label: str | None
) -> ChangelogContext:
    """Everything the changelog page shows for one pair of captures, from the kept comparison.

    Raises:
        NeedsRederiving, KeyError, ValueError: See :func:`kept_comparison`.
    """
    held, _old, _new, _mode = kept_comparison(archive, old_label, new_label)
    return ChangelogContext(
        changelog=held.changelog,
        asset_diff=held.asset_diff,
        asset_previews=held.asset_previews,
        versions=picker_versions(archive),
        pages=held.pages,
    )


def changelog_page_context(
    archive: Archive, old_label: str | None, new_label: str | None, kind: str, slug: str
) -> PageContext:
    """One page of a changelog, for a repository or a logic function.

    Raises:
        KeyError: If the pair has no such page. The server turns that into a
            404, which is the honest answer -- a page exists exactly when
            something changed, so asking for one that does not is asking about
            a repository this patch did not touch.
        NeedsRederiving, ValueError: See :func:`comparable`. Drawn from the same
            pair as the index, so a page and the index it was linked from can
            never be answering different questions.
    """
    held, old, new, mode = kept_comparison(archive, old_label, new_label)
    pages = held.pages
    page = pages.find(kind, slug)
    if page is None:
        raise KeyError(f"{new.label} has no {kind} page for {slug!r}")
    # The same destination the rule browser links table reads to, so the two
    # surfaces that draw a rule draw the same rule -- highlighted the same way
    # and reaching the same places. None where this capture kept no manifest,
    # and then a table read is drawn like any other and links nowhere.
    where = _section_destination(new) if new.holds(Artefact.MANIFEST) else None
    return PageContext(
        page=page,
        pages=pages,
        old_label=old.label,
        new_label=new.label,
        mode=mode,
        marked={
            rule.name: marked_rule_html(rule.rule, where)
            for rule in page.rules
            if rule.rule
        },
    )


# ----------------------------------------------------------------------
# a rule, drawn in its kinds
# ----------------------------------------------------------------------


#: What each :class:`Kind` is, and a token that really is one.
#:
#: **The key is generated from the enum**, so a kind added to
#: :mod:`logic.highlight` and not described here raises rather than quietly
#: going unlisted -- see :func:`colour_key`. A key that silently omits a colour
#: the page draws is worse than no key: the reader concludes the colour means
#: nothing.
#:
#: Each sample is put through the same :func:`classify` the page uses, so the
#: swatch beside a name is drawn by the classifier rather than by a colour
#: typed in twice. A sample that stopped being its own kind is a test failure.
KIND_WORDS: dict[Kind, tuple[str, str]] = {
    Kind.KEYWORD: ("The language the rules are written in.", "if"),
    Kind.OURS: (
        "This project's own words, and nobody else's -- `then`, and "
        "`is set` / `is not set` as one phrase.",
        "then",
    ),
    Kind.INVENTED: (
        "A name this project made up: a loop counter, the compiler's scratch "
        "register, a hoisted read. The game's own `t` and `i` are not these.",
        "index",
    ),
    Kind.SAVE: ("A read of the player's save.", "save.Meals"),
    Kind.CACHE: ("A read of the game's own working cache.", "cache.DNSM"),
    Kind.TABLE: (
        "A read of a table the game ships. On this page it is a link to the "
        "repositories built from that section.",
        "CustomLists.Research",
    ),
    Kind.CALL: ("A function the rule calls.", "floor(1)"),
    Kind.NUMBER: ("A number the build ships.", "42"),
    Kind.STRING: ("A string the build ships, quotes included.", '"GODSHARD_SET"'),
    Kind.ANNOTATION: (
        "The name behind a slot the atlas has **confirmed**. Drawn to be read: "
        "it is what the naming work paid for.",
        "save.PlayerStuff[71 = Dungeon XP]",
    ),
    Kind.PROPOSAL: (
        "A name **nobody has confirmed**. Drawn like a note in the margin, "
        "because that is what it is.",
        "save.Meals[0 ?Meal levels]",
    ),
    Kind.MARKER: (
        "The `=` or `?` of an annotation, and the difference between a slot "
        "the atlas agreed to and a name nobody has.",
        "save.PlayerStuff[71 = Dungeon XP]",
    ),
    Kind.SPAN: ("A resolved run of slots.", "save.TowerInfo[9..17]"),
    Kind.COMMENT: ("A note the renderer added.", "# a note"),
    Kind.OPERATOR: ("Arithmetic and comparison.", "a + b"),
    Kind.PUNCTUATION: ("Brackets and commas.", "(a)"),
    Kind.PLAIN: (
        "Named by nothing above, and drawn as nothing -- the game's own "
        "parameter letters and engine residue. A kind the classifier cannot "
        "name renders plain rather than guessing.",
        "t",
    ),
}


@dataclass(frozen=True, slots=True)
class KindSwatch:
    """One row of the colour key: what a kind is, drawn as itself."""

    name: str
    what: str
    #: The sample through the same classifier and the same renderer the rule
    #: above it went through. Not a colour named twice.
    sample_html: str


def colour_key() -> list[KindSwatch]:
    """Every kind a rule is drawn in, in the enum's own order.

    There are seventeen, and without a key three colour systems share the page
    with nothing saying which is which.

    Raises:
        KeyError: If :class:`Kind` has gained a member :data:`KIND_WORDS` does
            not describe. Loud rather than silent: a key that lists sixteen of
            seventeen colours teaches a reader that the seventeenth means
            nothing.
    """
    return [
        KindSwatch(
            name=words(kind.value),
            what=KIND_WORDS[kind][0],
            sample_html=to_app(classify(KIND_WORDS[kind][1])),
        )
        for kind in Kind
    ]


def marked_rule_html(rows: tuple[MarkedRow, ...], where: Destination | None) -> str:
    """One changed rule, marked *and* drawn in its kinds, as a `<pre>` body.

    The changelog is where a rule is read most, and drawn there as plain text
    the diff stripe is the only colour on the page.

    **The line is classified whole and then cut at the marks**, never the other
    way round: a mark covers a slice and does not respect a token -- half of
    `cache.DNSM.SailzCR` can sit inside a changed run -- so a run classified on
    its own would see `cache.DNSM.Sai` and call it nothing.

    **What moved and what a token is are said in different languages**, which
    is what stops a green `cache.` read being taken for an added line. A mark
    is weight, slant, strikethrough, a wash behind the run and a gutter down
    the line; a kind is the colour of the text. Neither borrows the other's
    device, so the three systems on this page -- and phase 5's changed pixel --
    stay three.

    Built here and not in the page's script, for the reason `formula_html` is:
    a second classifier written in JavaScript would disagree with this one
    about what a token is, and nothing would fail when it did.
    """
    return "\n".join(_marked_line_html(row, where) for row in rows)


def _marked_line_html(row: MarkedRow, where: Destination | None) -> str:
    """One line of a marked rule: its runs, and the gutter its state earns."""
    if row.elided:
        return f'<span class="elided">… {row.elided} unchanged lines</span>'
    runs = cut(classify(row.text), [len(span.text) for span in row.spans])
    body = "".join(
        f'<span class="{span.state}">{to_app(run, where)}</span>'
        if span.changed
        else to_app(run, where)
        for span, run in zip(row.spans, runs, strict=True)
    )
    marked = [span.state for span in row.spans if span.changed]
    return f'<span class="line line-{marked[0] if marked else "same"}">{body}</span>'
