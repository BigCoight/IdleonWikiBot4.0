"""A patch's changes, as the wiki's two-column changelog.

The same facts the app's changelog shows, in the form the wiki's pages use: two
columns side by side, what changed on the left and what arrived on the right.
The columns are literal ``div`` markup rather than a template, because that is
what the wiki's own pages carry.

**Rows that went away have nowhere to go in a two-column form**, and dropping
them silently would be a change nobody could disagree with. They keep the left
column under a heading that says what they are.

One page per repository, under the category the repository declares, which is
where the wiki already keeps them.
"""

from __future__ import annotations

from idleonwikibot.core.diff.changelog import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.wiki import template

#: The markup that opens the pair of columns, and what closes them.
OPEN = '<div class="GenericFlex"><div class="GenericChild">\n'
BETWEEN = '</div><div class="GenericChild">\n'
CLOSE = "</div></div>"

#: How deep a line sits. The row's own name is at the top, its fields one in,
#: and a field inside one of the row's values one further.
ROW, FIELD, INSIDE = 0, 1, 2


def _bold(text: str, depth: int) -> str:
    return template.inline("patchnote/bold", text, depth) + "\n"


def _field(line: FieldLine, depth: int) -> str:
    """One field, before and after.

    A note is a remark about the field rather than a value of it -- how many
    more elements changed than are listed -- so it is written as a label and
    not pushed through the two value columns, where it would read as a change
    from nothing to nothing.
    """
    if line.note:
        return _bold(line.label, depth)
    out = template.inline("patchnote", line.label, line.before, line.after, depth)
    out += "\n"
    for nested in line.inside:
        out += _field(nested, depth + 1)
    return out


def _row(row: RowLine) -> str:
    """One row: its name, then its fields under the values they sit inside.

    Named the way a reader knows it and not the way the export is keyed. The
    app's changelog shows both -- `Lucky Candle  (Quest111)` -- because a
    reader there is checking our own data; a wiki reader is not.
    """
    out = _bold(row.title or row.key, ROW)
    for where, lines in row.groups:
        if where:
            out += _bold(where, FIELD)
            out += "".join(_field(one, INSIDE) for one in lines)
            continue
        out += "".join(_field(one, FIELD) for one in lines)
    if row.hidden:
        out += _bold(f"{row.hidden} more field(s) this changelog does not show", FIELD)
    return out


def _section(heading: str, rows: list[RowLine]) -> str:
    """One table: a heading, its rows, and the marker that closes it."""
    if not rows:
        return ""
    out = template.inline("patchnote/head", f"changed={heading}") + "\n"
    out += "".join(_row(one) for one in rows)
    return out + "|}\n\n"


def page_text(page: Page) -> str:
    """One repository's changes, as the two-column page.

    The heading on each table is the repository's own title. The reference
    export grouped its rows by the *kind* of thing each one is -- ``Bow``,
    ``Pickaxe`` -- which is a fact about an item that a changelog row does not
    carry, so it is not invented here.
    """
    changed = [one for one in page.rows if one.kind == "changed"]
    removed = [one for one in page.rows if one.kind == "removed"]
    added = [one for one in page.rows if one.kind == "added"]

    left = _section(page.title, changed) + _section(f"{page.title} -- removed", removed)
    right = _section(page.title, added)

    for note in page.notes:
        left += _bold(note.text, ROW)

    return OPEN + "==Changes==\n" + left + BETWEEN + "==New==\n" + right + CLOSE


def pages(patch: PatchPages) -> list[tuple[str, str]]:
    """Every repository that changed, by the path its page is filed under.

    Returns:
        ``(<category>/<RepoName>, text)`` pairs. A repository that did not
        change gets no page at all: a page existing is what says something
        happened.
    """
    return [
        (f"{one.category}/{one.slug}" if one.category else one.slug, page_text(one))
        for one in patch.data
        if one.rows or one.notes
    ]
