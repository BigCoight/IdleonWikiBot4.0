"""Two renderings of a changelog page, from the one structure.

:mod:`diff.changelog` builds pages that know nothing about how they are shown.
This turns one into plain text for a terminal and into markdown for the written
document; the app's templates are the third reader of the same structure, and
they live with the app.

Keeping the three apart is decision 44 made concrete. The changelog has to stay
renderable without a server running, so nothing in a page may assume one -- and
the moment a page carried pipes or angle brackets, one of the three would have
to strip them out again.
"""

from __future__ import annotations

from idleonwikibot.core.diff.changelog import Page, PatchPages

#: What each kind of entry is marked with in the terminal.
MARKS = {"added": "+", "removed": "-", "changed": "~"}

#: And in a table, where a symbol has room to be a word.
WORDS = {"added": "**new**", "removed": "**gone**", "changed": ""}


def _plain(text: str) -> str:
    """A note without its markdown emphasis, for the terminal."""
    return text.replace("**", "").replace("`", "")


def _cell(text: str) -> str:
    """One value, safe to put in a table cell."""
    return text.replace("|", "\\|")


# ----------------------------------------------------------------------
# plain text


def render_page(page: Page) -> str:
    """One page for a terminal: indented, no table drawing."""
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
            head = edit.reading or edit.maths
            lines.append(f"        {edit.kind.title():8} {head}")
            if edit.beneath:
                lines.extend(f"                   {one}" for one in edit.beneath)
            elif edit.reading is not None:
                lines.append(f"                   {edit.maths}")
        if rule.whole:
            lines.append(f"        ({rule.why})")
            lines.extend(f"        {row.mark} {row.text}" for row in rule.whole)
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


def page_markdown(page: Page, pages: PatchPages) -> str:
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
        lines += _rule_list(page)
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


def _rule_list(page: Page) -> list[str]:
    """A function's rules: a heading each, then what changed inside it.

    Not a table. A rule's change is a sentence and the maths under it, and
    neither belongs in a cell -- a formula in a table column wraps into
    something nobody can read.
    """
    detailed = [rule for rule in page.rules if rule.edits or rule.whole]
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
                lines += [f"- **{edit.kind.title()}** `{edit.maths}`"]
            elif edit.beneath:
                # A branch, so the sentence names it and the reads go one to a
                # line underneath. There is no single-line maths to print: the
                # body is the thing that would be a wall.
                lines += [f"- **{edit.kind.title()}** {edit.reading}"]
                lines += [f"  - {line}" for line in edit.beneath]
            else:
                lines += [
                    f"- **{edit.kind.title()}** {edit.reading}",
                    f"  <br>`{edit.maths}`",
                ]
        if rule.whole:
            # A fenced block and not a list. The rule is being shown as a rule,
            # and the marks down its left edge are the whole point -- a list
            # item would reflow them into the prose.
            lines += [f"*{rule.why}.*", "", "```diff"]
            lines += [f"{row.mark} {row.text}" for row in rule.whole]
            lines += ["```"]
        lines.append("")
    return lines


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
