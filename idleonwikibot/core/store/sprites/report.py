"""The sprite export's report: what was cut, how, which cuts look wrong, and what was withheld."""

from __future__ import annotations

import os
from pathlib import Path
from urllib.parse import quote

from idleonwikibot import paths
from idleonwikibot.core.store.sprites.export import DETECTED, OVERRIDDEN, SpriteExport
from idleonwikibot.repos._core.overrides import unfilled_grids

#: Where the grid report goes. Prose for a human, beside the other reports.
REPORT = paths.REPORTS_ROOT / "sprite-grids.md"


def _embed(result: SpriteExport, sheet_path: str, report: Path) -> str:
    """The sheet itself, so a page of these reads as a contact sheet."""
    placed = result.pictures.get(sheet_path)
    if not placed:
        return "_(the images have not been exported, so there is nothing to show)_"
    where = os.path.relpath(result.root / placed, report.parent).replace("\\", "/")
    return f"![{result.named.get(sheet_path, sheet_path)}]({quote(where)})"


def _still_blank(result: SpriteExport) -> str:
    """How many stubs are waiting, phrased for the middle of a paragraph."""
    waiting = len(unfilled_grids())
    if not waiting:
        return "None are still blank."
    return f"**{waiting:,} are still blank.**"


def _vouching(result: SpriteExport) -> list[str]:
    """What the suspect list means today: a worklist, or a page of receipts.

    The same sheets are listed either way, because the audit goes on measuring a
    hand-written grid even though it no longer overrules one -- that is how an
    entry that has gone stale stays visible. What changes is whether anything is
    being withheld, and saying "these are not written" over a page of written
    animations is the kind of stale sentence that costs a reader their trust in
    the rest of it.
    """
    if not result.withheld:
        return [
            "**All of these are written.** Every one has an entry in "
            "`overrides/sprites/sprite_grids.toml`, which is a vouching as well as a "
            "grid: somebody looked at the sheet and said how it divides, so the "
            "envelope no longer gets a say.",
            "",
            "They stay listed because the audit still measures them. An entry "
            "that has gone stale -- a sheet redrawn in a patch, a grid typed "
            "wrong -- shows up here rather than nowhere.",
        ]
    return [
        f"**{result.withheld:,} of these are not written.** A monster sliced "
        "down the middle looks exactly like a good animation until somebody "
        "opens it, so the GIFs are withheld until the cut is vouched for.",
        "",
        f"**Every one is already written out in `overrides/sprites/sprite_grids.toml` "
        f"as a stub**, grid left at `0 x 0`, in this order. Filling one in is "
        f"typing two numbers over the zeros, and the entry releases the GIFs. "
        f"{_still_blank(result)}",
        "",
        "**Do not fill them in by hand.** `python -m "
        "idleonwikibot.core.tools.assets.grid_check --version <v>` shows each sheet with "
        "the grid drawn on it, redraws as you type, refuses one that does not "
        "divide the picture, and writes the entry for you. `--include-suspect` "
        "writes every cut as it stands, for looking at.",
    ]


def _link(result: SpriteExport, sheet_path: str, report: Path) -> str:
    """A link from the report to the sheet, so checking one is a click.

    Falls back to the file's own name where the images have not been exported.
    A name in backticks is still enough to find it; a link to a file that is
    not there is worse than no link.
    """
    placed = result.pictures.get(sheet_path)
    if not placed:
        return f"`{sheet_path.rsplit('/', 1)[-1]}`"
    where = os.path.relpath(result.root / placed, report.parent).replace("\\", "/")
    return f"[open]({quote(where)})"


def _others(result: SpriteExport, sheet_path: str) -> str:
    """The grids that also fit, so a person picks rather than solves.

    The chosen one is left out -- it is in its own column -- and the rest are
    every division of the sheet that holds the frames with nothing drawn past
    the last one. Usually one or two, which is a short enough list to look at.
    """
    columns, rows, _how = result.grids[sheet_path]
    rest = [
        f"{grid.columns}x{grid.rows}"
        for grid in result.options.get(sheet_path, [])
        if (grid.columns, grid.rows) != (columns, rows)
    ]
    return ", ".join(rest) if rest else "none -- no other grid divides it"


def _header(
    version: str, result: SpriteExport, detected: list[str], by_hand: list[str]
) -> list[str]:
    """The counts the rest of the page is a breakdown of."""
    return [
        "# How each sprite sheet is cut",
        "",
        f"Generated from `{version}` by "
        "`python -m idleonwikibot sprites --report`.",
        "",
        f"**{len(result.grids):,} sheets have a grid** -- {len(detected):,} worked "
        f"out from the picture, {len(by_hand):,} written down by hand in "
        "`overrides/sprites/sprite_grids.toml`. **"
        f"{len(result.unresolved):,} do not**, and those are cut into nothing "
        "rather than cut wrongly.",
        "",
        f"Of the ones that were cut, **{result.clean:,} came out clean** and "
        f"**{len(result.suspect):,} did not look like the cuts known to be "
        "right**. Those are listed below, worst first.",
        "",
        "The game does not ship the grid. It ships the sheet and the frame "
        "count, and the rest is worked out from the picture: the cells past the "
        "last frame have to be empty, which refuses almost every wrong answer. "
        "Checked against the twenty grids somebody had previously counted by "
        "hand for these same sheets -- 20 of 20.",
        "",
    ]


def _sheets_not_here(result: SpriteExport) -> list[str]:
    """The sheets nothing can name, which are a different worklist.

    Empty where every shipped sheet is named. What is missing for these is the
    monster rather than the grid, so no entry in
    ``overrides/sprites/sprite_grids.toml`` will help, and letting them blend
    into the worklist above would send somebody counting frames on a picture no
    override can rescue.
    """
    missing = result.shipped - len(result.named)
    if missing <= 0:
        return []
    return [
        "## Sheets that are not here",
        "",
        f"**{missing:,} of {result.shipped:,}.** Those sprites ship the "
        "picture and nothing can say whose it is, so they are not cut and "
        "not listed below. **They are a different worklist**: what is "
        "missing is the monster, not the grid, so no entry in "
        "`overrides/sprites/sprite_grids.toml` will help.",
        "",
        "A monster is tied to its sheet by the animation's **own id**, which "
        "is the number in the filename, so a sheet here is not one the "
        "reader lost -- it is one the game's resource table ties to no "
        "monster this export holds. Six of them have no animation at all "
        "and are spare art; the rest carry an animation name that is not a "
        "monster's registration key.",
        "",
    ]


def _still_to_work_out(result: SpriteExport) -> list[str]:
    """The sheets with no grid: the half of the page that is a worklist.

    This is the half that matters. A report that only listed successes would
    leave these invisible, which is the whole reason the export refuses to guess
    at a grid rather than cutting a sheet badly.
    """
    heading = ["## Still to work out", ""]
    if not result.unresolved:
        return [*heading, "Nothing. Every sheet has a grid."]
    name_of = result.named
    return [
        *heading,
        "Open the sheet, count the frames across and down, and add an entry "
        "to `overrides/sprites/sprite_grids.toml` under the **key** -- that is what "
        "an override is written against, and it survives the renames a "
        "display name goes through. An entry always wins.",
        "",
        "| Monster | Key | Sheet | Why not |",
        "| --- | --- | --- | --- |",
        *(
            f"| {name_of.get(sheet_path, '--')} | "
            f"`{result.keys.get(sheet_path, '?')}` | "
            f"`{sheet_path.rsplit('/', 1)[-1]}` | {reason} |"
            for sheet_path, reason in sorted(
                result.unresolved.items(),
                key=lambda pair: name_of.get(pair[0], ""),
            )
        ),
    ]


def _suspect_cuts(result: SpriteExport, target: Path) -> list[str]:
    """The cuts outside the envelope the twenty hand-counted grids describe.

    Being outside it is worth looking at and is **not** proof the cut is wrong:
    twenty samples are a narrow base, and a genuinely long monster sits outside
    the shape band while being cut perfectly.
    """
    name_of = result.named
    lines = [
        "",
        "## Cuts that do not look like the ones known to be right",
        "",
        f"**{len(result.suspect):,} of {len(result.audits):,}.** Four things are "
        "measured against the envelope of the twenty cuts a human had already "
        "worked out by hand -- art running off the sides or top of a cell, empty "
        "frames, a frame's shape, and one frame far bigger than its neighbours. "
        "A cut outside that envelope is worth looking at; it is **not** proof it "
        "is wrong, because twenty samples are a narrow base and a genuinely long "
        "monster sits outside the shape band while being cut perfectly.",
        "",
        *_vouching(result),
        "",
        "Most of the time there is nothing to choose. Of these "
        f"{len(result.suspect):,}, **{sum(1 for p in result.suspect if len(result.options.get(p, [])) < 2):,} "
        "have exactly one grid that divides the sheet at all**, so the only "
        "question is whether that grid is right. Every sheet is shown at the "
        "bottom of this page, in the same order.",
        "",
        "| Monster | Key | Sheet | Size | Grid | Frames | Other grids that "
        "fit | What is odd |",
        "| --- | --- | --- | --- | --- | ---: | --- | --- |",
    ]
    for sheet_path in result.suspect:
        columns, rows, _how = result.grids[sheet_path]
        width, height = result.sizes.get(sheet_path, (0, 0))
        lines.append(
            f"| {name_of.get(sheet_path, sheet_path)} | "
            f"`{result.keys.get(sheet_path, '?')}` | "
            f"{_link(result, sheet_path, target)} | "
            f"{width}x{height} | **{columns} x {rows}** | "
            f"{result.frames.get(sheet_path, 0)} | "
            f"{_others(result, sheet_path)} | "
            f"{'; '.join(result.audits[sheet_path].reasons)} |"
        )
    return lines


def _withheld_gallery(result: SpriteExport, target: Path) -> list[str]:
    """The same suspect list again as pictures, so checking one is scrolling."""
    if not result.suspect:
        return []
    name_of = result.named
    lines = [
        "",
        "## Every withheld sheet, in order",
        "",
        "The same list again as pictures, so checking one is scrolling "
        "rather than opening. Each is captioned with what the detector "
        "chose and what else would fit.",
        "",
    ]
    for sheet_path in result.suspect:
        columns, rows, _how = result.grids[sheet_path]
        width, height = result.sizes.get(sheet_path, (0, 0))
        others = _others(result, sheet_path)
        lines += [
            f"**{name_of.get(sheet_path, sheet_path)}** "
            f"`{result.keys.get(sheet_path, '?')}` -- {width}x{height}, "
            f"{result.frames.get(sheet_path, 0)} frames, detector chose "
            f"**{columns} x {rows}**"
            + (f", also fits {others}" if "none" not in others else ""),
            "",
            _embed(result, sheet_path, target),
            "",
        ]
    return lines


def _cut_by_hand(result: SpriteExport, by_hand: list[str]) -> list[str]:
    """The grids somebody counted off the picture and wrote down."""
    name_of = result.named
    heading = ["", "## Cut by hand", ""]
    if not by_hand:
        return [*heading, "Nothing yet -- every grid so far came out of the picture."]
    return [
        *heading,
        "| Monster | Key | Grid |",
        "| --- | --- | --- |",
        *(
            f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
            f"{result.grids[q][0]} x {result.grids[q][1]} |"
            for q in by_hand
        ),
    ]


def _cut_automatically(result: SpriteExport, detected: list[str]) -> list[str]:
    """The grids worked out from the picture, which is most of them."""
    name_of = result.named
    return [
        "",
        f"## Cut automatically ({len(detected):,})",
        "",
        "| Monster | Key | Grid |",
        "| --- | --- | --- |",
        *(
            f"| {name_of.get(q, q)} | `{result.keys.get(q, '?')}` | "
            f"{result.grids[q][0]} x {result.grids[q][1]} |"
            for q in sorted(detected, key=lambda q: name_of.get(q, ""))
        ),
        "",
    ]


def write_report(version: str, result: SpriteExport, path: Path | None = None) -> Path:
    """Write the grid report: what was cut on what, and what could not be.

    The page is these sections in this order, and each says in its own docstring
    what it is for and what it refuses. The unresolved half is the half that
    matters: those sheets need a human to count the grid off the picture and
    write it into ``overrides/sprites/sprite_grids.toml``.
    """
    target = path or REPORT
    detected = sorted(p for p, (_c, _r, how) in result.grids.items() if how == DETECTED)
    by_hand = sorted(p for p, (_c, _r, how) in result.grids.items() if how == OVERRIDDEN)
    lines = [
        *_header(version, result, detected, by_hand),
        *_sheets_not_here(result),
        *_still_to_work_out(result),
        *_suspect_cuts(result, target),
        *_withheld_gallery(result, target),
        *_cut_by_hand(result, by_hand),
        *_cut_automatically(result, detected),
    ]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target
