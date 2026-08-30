"""Two renderings of a changelog page, from the one structure.

:mod:`diff.changelog` builds pages that know nothing about how they are shown.
This turns one into plain text for a terminal and into markdown for the written
document; the app's templates are the third reader of the same structure, and
they live with the app.

The changelog has to stay renderable without a server running, so nothing in a
page may assume one -- and
the moment a page carried pipes or angle brackets, one of the three would have
to strip them out again.
"""

from __future__ import annotations

from html import escape

from idleonwikibot.core.diff.changelog import Page, PatchPages
from idleonwikibot.core.diff.whole import (
    ADDED,
    CHANGED,
    REMOVED,
    MarkedRow,
    MarkedSpan,
    plain,
)
from idleonwikibot.core.logic.highlight import Piece, classify, cut, to_document

#: What each kind of entry is marked with in the terminal.
MARKS = {"added": "+", "removed": "-", "changed": "~"}

#: And in a table, where a symbol has room to be a word.
WORDS = {"added": "**new**", "removed": "**gone**", "changed": ""}

#: How each state of a marked rule is drawn in a document. Strikethrough,
#: bold and italic -- the three carry "removed", "new" and "changed" on their
#: own, in any renderer, which is what lets the colour be an extra rather than
#: the message. HTML tags and not markdown `~~`/`**`/`_`, because a rule is code
#: and `Have_ban_i`, `"GODSHARD_SET"` and `save.OptionsListAccount[484]` are all
#: markdown syntax outside a fence -- and the fence has to go, because nothing
#: renders inside one.
TAGS = {ADDED: ("<b>", "</b>"), REMOVED: ("<s>", "</s>"), CHANGED: ("<i>", "</i>")}

#: Green for new, red for changed, grey for removed. **GitHub strips `style`**,
#: and these pages are pushed there, so all of this is an extra a local viewer
#: gets and the emphasis is what always lands.
#:
#: Removed used to take no colour, on the reasoning that strikethrough says it
#: on its own. It still does -- this is the stripe's colour, and a line has to
#: have one.
COLOURS = {ADDED: "#2da44e", CHANGED: "#cf222e", REMOVED: "#6e7781"}

#: The wash behind a marked run. **Translucent rather than a flat tint**: the
#: file cannot know whether it will be opened on a white ground or a dark one
#: and carries no media query, and an alpha over the reader's own background
#: is right on both. Low, because the run underneath is the thing being read.
WASH = {ADDED: "rgba(45,164,78,0.13)", CHANGED: "rgba(207,34,46,0.13)",
        REMOVED: "rgba(110,119,129,0.16)"}

#: The gutter a line carrying a mark gets, so a change is findable down a
#: 76-line rule without reading a character of it.
#:
#: `inline-block` and not `block`: inside a `<pre>` a block-level line would
#: take its break from the box *and* from the newline after it in the file,
#: and the rule would come out double-spaced. Inline-block draws the border
#: full height and lets the file keep one source line per line of rule, which
#: is what keeps the raw `.md` readable.
STRIPE = "display:inline-block;border-left:3px solid {colour};padding-left:6px"

#: The same box on a line with nothing marked, so the code stays in one column.
NO_STRIPE = STRIPE.format(colour="transparent")

#: What the fold above a printed rule says. Folded because `BoatUpgCostQty` is
#: 76 lines and eight rules changed on this patch: open, the page is a wall.
FOLD = "the whole rule"


def _plain(text: str) -> str:
    """A note without its markdown emphasis, for the terminal."""
    return text.replace("**", "").replace("`", "")


def _cell(text: str) -> str:
    """One value, safe to put in a table cell."""
    return text.replace("|", "\\|")


# ----------------------------------------------------------------------
# plain text


def render_page(page: Page, full: bool = False, colour: bool = False) -> str:
    """One page for a terminal: indented, no table drawing.

    Args:
        full: Also print each changed rule whole underneath its bullets. Off by
            default -- see the note where it is used.
        colour: Draw the marks in ANSI. The caller decides, because it is the
            one that knows whether it is writing to a terminal or into a file.
    """
    lines = [f"{page.title}  ({page.summary})", ""]
    for note in page.notes:
        lines += [f"    {_plain(note.text)}", ""]
    for row in page.rows:
        lines.append(f"    {MARKS[row.kind]} {row.heading}")
        for one in row.fields:
            if one.note:
                lines.append(f"        ({one.label})")
            else:
                lines.append(f"        {one.label}: {one.before} -> {one.after}")
        if row.hidden:
            lines.append(f"        ({row.hidden} more field(s), not shown here)")
    for rule in page.rules:
        lines.append(f"    {MARKS[rule.kind]} {rule.name}")
        for edit in rule.edits:
            lines.append(f"        {edit.kind.title():8} {edit.said}")
            if edit.beneath:
                lines.extend(f"                   {one}" for one in edit.beneath)
            elif edit.reading is not None:
                lines.append(f"                   {edit.maths}")
        if rule.why:
            lines.append(f"        ({rule.why})")
        if rule.rule and full:
            # Behind a flag. 461 lines of rule for the eight pages of one patch:
            # the written page is where a reader goes to look at a change, and
            # the terminal is where they scan for one. The marks are dropped
            # ANSI where the caller says there is colour to use, and the marks
            # dropped where there is not. There is no `+`/`-` gutter;
            # `logic-diff --full` prints the unified diff for a reader who wants
            # both sides spelled out.
            lines.extend(
                f"        {line}" for line in plain(rule.rule, colour)
            )
    if page.more:
        lines.append(f"    ... and {page.more} more")
    return "\n".join(lines)


def render_index(pages: PatchPages, kind: str) -> str:
    """The list of one kind of page, for a terminal."""
    chosen = pages.data if kind == "data" else pages.logic
    if not chosen:
        return "Nothing changed."
    width = max(len(one.title) for one in chosen)
    return "\n".join(f"    {one.title:<{width}}  {one.summary}" for one in chosen)


# ----------------------------------------------------------------------
# markdown


def page_markdown(page: Page, pages: PatchPages, colour: bool = False) -> str:
    """One page as a document, standing on its own.

    It names the two builds it compares, because a page split out of a patch is
    a page somebody can arrive at from a link with no idea which two.
    """
    where = f" — {page.category}" if page.category else ""
    lines = [
        f"# {page.title}{where}",
        "",
        f"{pages.old_version} → {pages.new_version}. *{page.summary}.*",
        "",
    ]
    # Above the table: a note stands in for rows the table no longer lists, so
    # a reader meets the count before wondering where those rows went.
    for note in page.notes:
        lines += [note.text, ""]
    if page.rows:
        lines += _row_table(page)
    if page.rules:
        lines += _rule_list(page, colour)
    if page.more:
        lines += [f"…and {page.more} more, not listed.", ""]
    return "\n".join(lines)


def _row_table(page: Page) -> list[str]:
    """A repository's rows: one table, the thing that changed on the left.

    The left-hand column is a list of what changed, so a long section is
    skimmable without reading a single value. Each changed field is its own row
    underneath, which is the indent the wiki's pages use and the reason they
    read as a list of changes rather than a wall of diffs.
    """
    lines = ["| | What | Was | Is now |", "| --- | --- | --- | --- |"]
    for row in page.rows:
        lines.append(f"| {WORDS[row.kind]} | **{_cell(row.heading)}** | | |")
        for one in row.fields:
            if one.note:
                lines.append(f"| | *{_cell(one.label)}* | | |")
                continue
            lines.append(
                f"| | {_cell(one.label)} | {_cell(one.before)} | {_cell(one.after)} |"
            )
        if row.hidden:
            lines.append(f"| | *{row.hidden} more, not shown* | | |")
    lines.append("")
    return lines


def _rule_list(page: Page, colour: bool = False) -> list[str]:
    """A function's rules: a heading each, then what changed inside it.

    Not a table. A rule's change is a sentence and the maths under it, and
    neither belongs in a cell -- a formula in a table column wraps into
    something nobody can read.
    """
    detailed = [rule for rule in page.rules if rule.edits or rule.rule]
    lines: list[str] = []
    for kind, heading in (("added", "New rules"), ("removed", "Rules gone")):
        # A rule with no before-and-after -- one a patch brought or took away
        # whole -- has nothing to put under a heading of its own. Sixty-three
        # empty headings is what that looked like.
        named = [rule.name for rule in page.rules if rule.kind == kind and not rule.edits]
        if named:
            lines += [
                f"**{heading} ({len(named)}):** " + ", ".join(f"`{one}`" for one in named),
                "",
            ]
    for rule in detailed:
        lines += [f"### `{rule.name}`", ""]
        for edit in rule.edits:
            if edit.reading is None:
                lines += [f"- **{edit.kind.title()}** `{edit.said}`"]
            elif edit.beneath:
                # A branch, so the sentence names it and the reads go one to a
                # line underneath. There is no single-line maths to print: the
                # body is the thing that would be a wall.
                lines += [f"- **{edit.kind.title()}** {edit.said}"]
                lines += [f"  - {line}" for line in edit.beneath]
            else:
                lines += [
                    f"- **{edit.kind.title()}** {edit.said}",
                    f"  <br>`{edit.maths}`",
                ]
        if rule.why:
            lines += [f"*{rule.why}.*", ""]
        if rule.rule:
            lines += _marked_rule(rule.rule, colour)
        lines.append("")
    return lines


def _marked_rule(rows: tuple[MarkedRow, ...], colour: bool = False) -> list[str]:
    """The rule itself, folded, with every changed part marked where it sits.

    A `<pre>` block and not a fence: a fence renders no emphasis at all, and the
    marks are the whole point. Not markdown emphasis either -- outside a fence a
    rule's own characters are markdown syntax, and escaping the build's own text
    is the promise this project has already narrowed once.

    `<details>` because eight rules changed on this patch and one of them is 76
    lines. Folded, the page stays scannable and one click gives the formula;
    both work on GitHub, and in a plain-text read it is a section to scroll past.
    """
    lines = ["", f"<details><summary>{FOLD}</summary>", "", "<pre>"]
    for row in rows:
        if row.elided:
            lines.append(f"… {row.elided} unchanged lines")
            continue
        lines.append(_marked_line(row, colour))
    lines += ["</pre>", "", "</details>"]
    return lines


def _marked_line(row: MarkedRow, colour: bool = False) -> str:
    """One line of a rule: highlighted, marked, and striped if it changed.

    **The line is classified whole and then divided at the marks**, never the
    other way round. A mark covers a slice of the line and does not respect a
    token -- half of `cache.DNSM.SailzCR` can sit inside a changed run -- so a
    run classified on its own would see `cache.DNSM.Sai` and call it nothing.
    Each half keeps the kind the whole token earned.

    Three devices carry the marking, and only one of them is colour: the
    changed run keeps its `<b>`/`<i>`/`<s>`, everything unmarked steps back,
    and the line takes a gutter. Stripped of `style`, what is left is exactly
    what the page said before any of this -- the emphasis, and nothing else.

    **Without ``colour`` the emphasis is all that is written**, which is the
    same thing by a shorter route: no spans, no gutter, no wash, and a source
    file a person can read. The block stays a `<pre>` either way -- a fence
    renders no `<b>`, `<s>` or `<i>`, so fencing this surface would not make
    it plainer, it would delete what the page is for.
    """
    pieces = classify(row.text)
    runs = cut(pieces, [len(span.text) for span in row.spans])
    body = "".join(
        _span_markdown(span, run, colour)
        for span, run in zip(row.spans, runs, strict=True)
    )
    if not colour:
        return body
    marked_here = [span.state for span in row.spans if span.changed]
    if not marked_here:
        return f'<span style="{NO_STRIPE}">{body}</span>'
    return f'<span style="{STRIPE.format(colour=COLOURS[marked_here[0]])}">{body}</span>'


def _span_markdown(
    span: MarkedSpan, pieces: list[Piece], colour: bool = False
) -> str:
    """One span, highlighted, and marked for its state.

    **Everything unmarked steps back, across the whole block and not only on a
    line that changed.** The block exists because the rule changed; every line
    of it that did not is context, and context at full strength is what made
    bold stop working once the rest of the page gained colour.

    The leading whitespace is kept outside the emphasis: a bold run that starts
    with eight spaces draws a bar across the indent, and the indent is the
    rule's shape rather than part of what changed.

    The wash carries no text colour of its own. A marked run holds the same
    kinds as any other, and painting its unnamed pieces -- the game's own `t`
    and `i` -- the mark's colour would say they were a kind they are not.
    """
    state, text = span.state, span.text
    if state not in TAGS:
        return to_document(pieces, muted=colour) if colour else escape(text)
    before = len(text) - len(text.lstrip())
    after = len(text) - len(text.rstrip())
    head, inside, tail = cut(pieces, [before, len(text) - before - after, after])
    opened, closed = TAGS[state]
    if not colour:
        return (
            escape(text[:before])
            + f"{opened}{escape(text[before : len(text) - after])}{closed}"
            + escape(text[len(text) - after :])
        )
    body = f"{opened}{to_document(inside)}{closed}"
    return (
        to_document(head)
        + f'<span style="background:{WASH[state]}">{body}</span>'
        + to_document(tail)
    )


def index_markdown(pages: PatchPages, kind: str, link: str) -> list[str]:
    """One kind of page, as a table of links into the pages themselves."""
    chosen = pages.data if kind == "data" else pages.logic
    heading = "Data" if kind == "data" else "Logic"
    if not chosen:
        return [f"## {heading}", "", "Nothing changed.", ""]
    lines = [f"## {heading}", ""]
    if kind == "data":
        lines += [
            f"**{len(chosen)}** of {pages.repositories} repositories changed.",
            "",
            "| Repository | Where | What changed |",
            "| --- | --- | --- |",
        ]
        for page in chosen:
            where = f"{link}/{page.kind}/{page.slug}.md"
            lines.append(
                f"| [{page.title}]({where}) | {page.category} | {page.summary} |"
            )
    else:
        total = pages.read + pages.raw + pages.whole
        read = f"{pages.read} of {total} changes read as prose"
        if pages.whole:
            read += f", {pages.whole} in rules shown whole"
        lines += [
            f"**{len(chosen)}** functions changed, {pages.unchanged_rules} rules "
            f"unchanged. {read}.",
            "",
            "| Function | What changed |",
            "| --- | --- |",
        ]
        for page in chosen:
            where = f"{link}/{page.kind}/{page.slug}.md"
            lines.append(f"| [{page.title}]({where}) | {page.summary} |")
    lines.append("")
    return lines
