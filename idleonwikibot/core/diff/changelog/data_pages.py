"""The data pages of a patch: one per repository, with rows reported elsewhere or shifted noted."""

from __future__ import annotations

from idleonwikibot.core.diff.changelog.common import PAGE_LIMIT, VALUE_LIMIT
from idleonwikibot.core.diff.changelog.pages import Page, PageNote, RowLine
from idleonwikibot.core.diff.changelog.rows import _row_lines
from idleonwikibot.core.diff.data import ExportDiff
from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names

#: Rows one shift must cover before it is said once rather than listed. Eleven
#: rows of the same sentence is already a wall, and the one row that really
#: changed sits in the middle of them. A shift covering nine rows is still
#: listed.
SHIFT_LIMIT = 10


def _rows(count: int) -> str:
    return f"{count} row{'' if count == 1 else 's'}"


def _listed(names: list[str]) -> str:
    """`a`, `a and b`, `a, b and c` -- the way a sentence lists things."""
    if len(names) < 2:
        return names[0] if names else ""
    return ", ".join(names[:-1]) + f" and {names[-1]}"


def _reported_elsewhere(
    rows: list[RowLine], style: RowStyle
) -> tuple[PageNote, set[str]] | None:
    """Rows whose every change is a field another comparison answers better.

    `AssetRepo` is the case, and so far the only one: 157 of its 171 changed
    rows on 1.19 -> 1.20 are a picture's byte length, and the assets comparison
    holds every one of them plus 18 more, matched on content rather than on
    length. 2,903 lines of page restating a weaker version of section four.

    Declared by the model (``Meta.reported_by``), never derived: which
    comparison answers a field better is not something the field's name says.
    """
    if not style.reported_by:
        return None
    covered = {
        row.key
        for row in rows
        if row.kind == "changed"
        and row.fields
        and all(one.label in style.reported_labels for one in row.fields)
    }
    if not covered:
        return None
    where = sorted(set(style.reported_by.values()))[0]
    fields = [
        f"`{one}`"
        for one in sorted({
            one.label for row in rows if row.key in covered for one in row.fields
        })
    ]
    return PageNote(
        text=f"**{_rows(len(covered))} changed only in {_listed(fields)}.** "
        f"That is reported by {where}.",
        rows=len(covered),
    ), covered


def _shifted(rows: list[RowLine]) -> tuple[PageNote, set[str]] | None:
    """Rows that moved one numeric field by a constant, said once per constant.

    Fourteen items inserted into the slab order shift every later item, which
    `SlabItemOrderRepo` otherwise reports as **1,514 changed rows** -- the game
    inserting rows mid-array, one level down, where the *value* is the
    position.
    Said as one line per constant rather than one for the field, because five
    constants is five places rows went in, and that is worth seeing.
    """
    groups: dict[tuple[str, float], set[str]] = {}
    for row in rows:
        if row.kind != "changed" or len(row.fields) != 1:
            continue
        one = row.fields[0]
        try:
            delta = float(one.after) - float(one.before)
        except (TypeError, ValueError):
            continue
        groups.setdefault((one.label, delta), set()).add(row.key)
    big = {key: keys for key, keys in groups.items() if len(keys) >= SHIFT_LIMIT}
    if not big:
        return None
    covered = {key for keys in big.values() for key in keys}
    fields = _listed([f"`{field}`" for field in sorted({one for one, _ in big})])
    ordered = sorted(big.items(), key=lambda one: -len(one[1]))
    # "rose" and "fell" rather than a signed number: a reader is being told what
    # happened to the rows, and `+14` beside "by" reads as an operator.
    way = "rose" if all(delta > 0 for (_, delta), _ in ordered) else "moved"
    # One group covers every row the note counts, so naming the count again
    # would say the same number twice in one sentence.
    moves = _listed([
        f"by {abs(delta):g}" if len(ordered) == 1 else f"by {abs(delta):g} on {len(keys)}"
        for (_, delta), keys in ordered
    ])
    return PageNote(
        text=f"**{_rows(len(covered))} changed only in {fields}.** It {way} "
        f"{moves}.",
        rows=len(covered),
    ), covered


def data_pages(
    diff: ExportDiff,
    limit: int | None = PAGE_LIMIT,
    value_limit: int | None = VALUE_LIMIT,
    names: Names = UNRESOLVED,
) -> list[Page]:
    """A page per repository that a patch touched.

    Args:
        limit: Rows listed on one page before the rest become a count, or
            ``None`` for every row.
        value_limit: How much of one value is shown, or ``None`` for all of it.
    """
    found = []
    for repo in diff.touched:
        style = style_for(repo.name, repo.category)
        every = _row_lines(repo, style, value_limit, names)
        notes: list[PageNote] = []
        covered: set[str] = set()
        for collapse in (_reported_elsewhere(every, style), _shifted(every)):
            if collapse is not None:
                note, keys = collapse
                notes.append(note)
                covered |= keys
        # The note stands in for the rows, so they leave the table. It carries
        # its own count, which is what keeps the summary line's arithmetic
        # closing over a page that no longer lists them.
        # Asked the way a renderer asks it: a row that arrived or vanished is
        # written whatever it holds, because that it exists at all is the news,
        # and a row that only *changed* is written when it has something left to
        # say. A row with nothing to say is dropped before the page is cut, so
        # rows changed only in hidden fields never push a shown change past the
        # limit: `ItemRepo` on a patch that renumbers `slab_order` has over a
        # thousand of them.
        rows = [
            row for row in every
            if row.key not in covered and (row.kind != "changed" or row.fields)
        ]
        # **A row this page reports by nothing is counted by nothing.** A
        # changed row whose every difference was in a field the model hides is
        # not listed and has no note standing in for it, so counting it says a
        # number a reader cannot reconcile with what is in front of them:
        # `ItemRepo` said 1,520 changed over a page listing four, the other
        # 1,516 being the slab position it hides.
        changed = sum(
            1
            for row in every
            if row.kind == "changed" and (row.fields or row.key in covered)
        )
        state = "changed"
        if repo.only_in:
            state = "added" if repo.only_in == diff.new_version else "removed"
        if not rows and not notes and not repo.only_in:
            # **A page with nothing on it is not a page.** Every row this
            # repository changed was changed only in fields it hides, so there
            # is nothing to list and no note standing in for anything:
            # `NpcRepo` between 1.20 and 1.20d is two NPCs whose *derived*
            # placement moved, which is this project's doing rather than the
            # game's. The page is two empty columns under a heading.
            #
            # A repository that arrived or vanished whole is kept even so, on
            # the same reasoning as the row.
            continue
        found.append(
            Page(
                kind="data",
                slug=repo.name,
                title=style.title,
                category=repo.category,
                state=state,
                added=len(repo.added),
                removed=len(repo.removed),
                changed=changed,
                rows=rows[:limit],
                more=0 if limit is None else max(0, len(rows) - limit),
                shape_only=sum(1 for row in rows if row.shape_only),
                notes=tuple(notes),
            )
        )
    return found
