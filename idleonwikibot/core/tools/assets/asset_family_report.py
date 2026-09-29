"""Turning asset-family evidence into a document a human can review.

Split out of :mod:`asset_families`, which gathers the evidence. The two were one
module and the seam between them was the interesting part: **nothing here writes
a binding.** It writes a ranked proposal with its evidence, and a human confirms
it into ``overrides/names/asset_families.toml``. Keeping the gatherer free of the
report is what stops that boundary eroding one convenience at a time.

The document has two halves, and the difference is deliberate. *This round* is a
short list of families the bundle actually builds by name -- the only evidence
that demonstrates anything -- capped so one sitting can get through it.
*Everything still open* is the whole remainder, with its hints labelled as hints,
so a size coincidence can never be mistaken for a finding.
"""

from __future__ import annotations

from pathlib import Path

from idleonwikibot.core.tools.assets.asset_families import Family

#: How many proposals one review round carries. A document of 300-odd
#: candidates is not reviewable, and reviewing them all at once means none of
#: them benefits from the ones confirmed earlier. Each
#: confirmed binding sharpens the next round's evidence, so the count falls
#: faster later.
ROUND = 20


def write_report(
    found: dict[str, Family],
    confirmed: set[str],
    path: Path,
    settled: dict[str, int] | None = None,
) -> int:
    """List the families still to identify, best-evidenced first.

    Args:
        found: Every family, with its gathered evidence.
        confirmed: Prefixes a human has already bound in the override file.
        path: Where the document goes.
        settled: Prefixes another naming route already covers in full, with
            their sizes. Excluded for the same reason ``confirmed`` is -- there
            is no question left -- but reported separately, because the two are
            settled by different things and conflating them would hide that a
            route other than the override file is doing the work.

    Returns:
        How many are left, which is the number the caller reports.
    """
    settled = settled or {}
    pending = sorted(
        (
            f
            for p, f in found.items()
            if p not in confirmed and p not in settled
        ),
        key=lambda f: (-f.strength, -f.members, f.prefix),
    )
    covered = sum(f.members for p, f in found.items() if p in confirmed)
    lines = [
        *_preamble(confirmed, pending, covered, settled),
        *_round(pending),
        *_open_table(pending),
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return len(pending)


def _preamble(
    confirmed: set[str],
    pending: list[Family],
    covered: int,
    settled: dict[str, int],
) -> list[str]:
    """What the document is, and how to act on it."""
    settled_note = (
        [
            f"A further **{len(settled)} families**, covering "
            f"{sum(settled.values())} assets, are",
            "left out because every one of their files is already named some "
            "other way --",
            "usually because the filename *is* an item's internal name, so the "
            "game has",
            "already said what the picture is. A binding there could only "
            "restate the",
            "answer or override it with a worse one, and proposing one spends a "
            "review",
            "slot on a question nobody has.",
            "",
        ]
        if settled
        else []
    )
    return [
        "# Asset families still to identify",
        "",
        "Each row is a set of asset files named `<prefix><number>`, which is the",
        "game rendering some table as pictures. Naming the pictures means saying",
        "which table -- and that is a judgement I should not make on a size",
        "coincidence, so these are proposals, not findings.",
        "",
        "To confirm one, add it to `overrides/names/asset_families.toml`:",
        "",
        "```toml",
        "[[family]]",
        'prefix = "SumUpgIc"',
        'repo = "SummoningUpgradeRepo"',
        "offset = 0            # index of the first member",
        'evidence = "code"     # code | count | wiki',
        "```",
        "",
        "`offset` is the number on the *first* file: `Statue1.png` is the first",
        "statue, so offset 1.",
        "",
        f"**{len(confirmed)} families confirmed**, covering {covered} assets. "
        f"**{len(pending)} left**, covering {sum(f.members for f in pending)}.",
        "",
        *settled_note,
    ]


def _round(pending: list[Family]) -> list[str]:
    """The next :data:`ROUND` proposals, as a section to review in one sitting.

    Only families the bundle actually builds by name get in. Padding the round
    out to twenty with the next-best size matches would fill it with exactly the
    coincidences that have twice produced wrong answers here -- a short round is
    the honest outcome when the evidence has run out.
    """
    ready = [f for f in pending if f.sites or f.reads][:ROUND]
    if not ready:
        return [
            "## This round",
            "",
            "Nothing left that the bundle builds by name. What remains is families",
            "with no evidence beyond their size, and a size is not evidence.",
            "",
        ]
    lines = [
        "## This round",
        "",
        f"The {len(ready)} best-evidenced of the {len(pending)} -- a sitting's "
        "review. Confirm",
        "what you can, then regenerate: each binding that lands gives the next",
        "round better evidence than this one had.",
        "",
        "Every family here is built by name somewhere in the bundle. One that",
        "matches a repository on size alone is not here and should not be -- 127",
        "families match something by size, and most of those mean nothing.",
        "",
    ]
    for family in ready:
        lines += [f"### `{family.prefix}` -- {family.members} files, {family.span}", ""]
        lines += _claim(family)
        lines += ["", *_hints(family), "", *_toml(family)]
    return lines


def _toml(family: Family) -> list[str]:
    """The override entry to paste, with a `?` wherever the evidence is missing.

    A `?` is deliberate and is not a placeholder to be tidied away: it marks the
    field this tool could not prove, and an entry confirmed with one still in it
    is a guess wearing a binding's clothes.
    """
    return [
        "```toml",
        "[[family]]",
        f'prefix = "{family.prefix}"',
        f'repo = "{family.by_section[0]}Repo"' if answered_outright(family) else 'repo = "?"',
        f"offset = {family.offset}" if family.offset is not None else "offset = ?",
        'evidence = "code"' if answered_outright(family) else 'evidence = "?"',
        "```",
        "",
    ]


def answered_outright(family: Family) -> bool:
    """Whether the game has answered this one outright.

    It has when a repository whose section is read beside the filename holds
    exactly as many rows as the family has files. A surplus means the family is
    not one picture per row, and what the extras are is a question a person has
    to answer -- so the entry to paste keeps its `?` rather than naming a
    repository the counts do not agree with.
    """
    candidate = family.by_section[0] if family.by_section else None
    return candidate is not None and family.by_section_rows.get(candidate) == (
        family.members
    )


def _claim(family: Family) -> list[str]:
    """The one sentence that says how strong this proposal actually is."""
    if family.by_section:
        candidate = family.by_section[0]
        rows = family.by_section_rows.get(candidate)
        if rows == family.members:
            return [
                f"The game reads **{candidate}**'s own section where it builds "
                f"this filename, and there is one file for each of its {rows} "
                "rows. This is the game's own answer and wants only a sanity "
                "check."
            ]
        return [
            f"The game reads **{candidate}**'s own section where it builds this "
            f"filename, but the family has {family.members} files for its "
            f"{rows} rows. What are the extra "
            f"{(family.members - rows) if rows is not None else 0} pictures?"
        ]
    if family.reads:
        reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2))
        return [
            f"Built where the game reads {reads}, but no repository owning one of "
            "those is the right size. Which table does the number count through?"
        ]
    where = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2))
    return [
        f"Built in {where}, which does not say what is being drawn. The function "
        "name is the only lead."
    ]


def _hints(family: Family) -> list[str]:
    """Everything that is suggestive and settles nothing, labelled as such."""
    hints = []
    if family.sites:
        sites = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2))
        hints.append(f"- Built in: {sites}")
    if family.reads and family.by_section:
        reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2))
        hints.append(f"- Reads: {reads}")
    if family.same_size:
        hints.append(f"- Same size as: {', '.join(family.same_size[:3])} -- a hint only")
    if family.similar:
        names = ", ".join(n for n, _ in family.similar[:3])
        hints.append(f"- Name resembles: {names} -- a hint only")
    return hints or ["- No further evidence."]


def _open_table(pending: list[Family]) -> list[str]:
    """Every family still open, with each column's weight spelled out."""
    lines = [
        "## Everything still open",
        "",
        "**Reads its section** is a repository whose own section is read right where",
        "the filename is built -- the game's own answer, and the only column that",
        "settles anything on its own.",
        "",
        "Columns: **Reads** is the table the game looks at in the same expression that",
        "builds the filename, and **Where used** the function around it. Those two are",
        "the game's own account of itself. **Same size** and **Similar name** are",
        "hints and nothing more.",
        "",
        "| Family | Files | Range | Reads its section | Reads | Where used "
        "| Same size | Similar name |",
        "| --- | ---: | --- | --- | --- | --- | --- | --- |",
    ]
    lines += [_row(family) for family in pending]
    lines.append("")
    return lines


def _row(family: Family) -> str:
    """One family as a table row. An em dash means the column has nothing."""
    sites = ", ".join(f"`{s}`" for s, _ in family.sites.most_common(2)) or "—"
    sizes = ", ".join(family.same_size[:3]) or "—"
    similar = ", ".join(n for n, _ in family.similar[:3]) or "—"
    span = family.span + ("" if family.contiguous else " (gaps)")
    reads = ", ".join(f"`{r}`" for r, _ in family.reads.most_common(2)) or "—"
    proven = ", ".join(f"**{n}**" for n in family.by_section[:3]) or "—"
    shown = (
        f"`{family.prefix}`"
        if family.searched_as in ("", family.prefix)
        else f"`{family.prefix}` (as `{family.searched_as}`)"
    )
    return (
        f"| {shown} | {family.members} | {span} | {proven} | {reads} "
        f"| {sites} | {sizes} | {similar} |"
    )
