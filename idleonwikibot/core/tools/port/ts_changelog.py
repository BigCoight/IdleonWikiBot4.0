"""What this TypeScript export says that the 3.0 fork's does not, and the reverse.

The export has one real reader outside this project, and it vendors the fork's
generated `model/`, `enum/` and `data/` verbatim. So this answers the question a
count of repositories cannot: not *which repositories exist*, but **whether the
shape handed to that reader is the shape it had**.

The page has two halves and they answer different questions. `ts_declarations`
reads what each side declares -- interfaces, enums, row counts -- and finds a
field that arrived where another left. `ts_values` reads the rows underneath and
finds the case no compiler catches: a field that keeps its name and changes what
it holds.

**Which tree was read is part of the answer, and the report states it.** There
are three 3.0-side trees on disk and they are eighteen months apart. The
consumer's own vendored copy is the newest and is what it actually reads;
`../IdleonWikiBot3.0-master` is two repositories behind it; `../IdleonWikiBot3.0`
stopped in April 2025 and every count taken from it is wrong. A report generated
against the stale tree looks exactly like a report generated against the right
one, which is why the source path and its date are stamped at the top of the
page rather than left to whoever ran the command.

**A difference here has two possible causes and this cannot tell them apart.**
The fork's export was produced from a different build of the game, so a value
that differs may be one this project changed or one the game changed. What the page says
is *what* changed between the two outputs, which is what somebody migrating a
consumer needs either way; `overrides/names/export_differences.toml` is where a
person states which of the two it was.
"""

from __future__ import annotations

import argparse
import datetime as dt
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.tools.port import declared_differences as declarations
from idleonwikibot.core.tools.port import port_coverage, ts_declarations, ts_values
from idleonwikibot.core.tools.port.ts_declarations import Side, read
from idleonwikibot.core.tools.port.ts_values import Verdict
from idleonwikibot.repos._core.renamed import current_repository

#: Where the report goes.
REPORT = paths.REPORTS_ROOT / "typescript-against-3.0.md"

#: How much of a value the page shows. Long enough to see which field of a
#: nested object moved, short enough that a table stays a table.
WIDTH = 88


@dataclass(frozen=True)
class Source:
    """The 3.0-side tree this run read, and when it was written.

    Carried rather than passed as a bare path so the report cannot be rendered
    without saying which tree produced it.
    """

    root: Path
    label: str

    @property
    def written(self) -> str:
        """The newest TypeScript file in the tree, as a date."""
        newest = max(
            (one.stat().st_mtime for one in self.root.rglob("*.ts")), default=0.0
        )
        if not newest:
            return "unknown"
        return dt.datetime.fromtimestamp(newest, tz=dt.UTC).date().isoformat()


def render(
    ours: Side,
    theirs: Side,
    verdicts: dict[str, Verdict],
    version: str,
    source: Source,
) -> str:
    """The whole page, in the order somebody migrating a consumer needs it."""
    lines = _preamble(ours, theirs, verdicts, version, source)
    lines += _values_changed(verdicts)
    lines += _values_gone(verdicts)
    lines += _values_renamed(verdicts)
    lines += _values_rejected(verdicts)
    lines += _pairings(verdicts)
    lines += _only_theirs(ours, theirs)
    lines += ts_declarations.sections(ours, theirs)
    return "\n".join(lines) + "\n"


def _only_theirs(ours: Side, theirs: Side) -> list[str]:
    """Every repository the fork emits and this project does not, and what
    became of it.

    Read out of `overrides/names/port_map.toml`, which is the same triage
    `still-to-port.md` renders and is verified on every run of it: a rename
    there has to name a 4.0 repository that exists and reads a section the
    source repository read. A repository absent from both tables is one nobody
    has looked at, and saying so is the point of the section.
    """
    triage = port_coverage.load_map()
    renamed = {f"{one}Repo" if not one.endswith("Repo") else one: value["to"]
               for one, value in (triage.get("renamed") or {}).items()}
    dropped = {f"{one}Repo" if not one.endswith("Repo") else one: value["reason"]
               for one, value in (triage.get("dropped") or {}).items()}
    missing = sorted(set(theirs.repos) - set(ours.repos))
    rows = []
    for name in missing:
        if name in renamed:
            rows.append((name, "renamed", f"emitted as `{renamed[name]}`"))
        elif name in dropped:
            rows.append((name, "dropped", dropped[name]))
        else:
            rows.append((name, "outstanding", "not ported; see `still-to-port.md`"))
    counts = Counter(one[1] for one in rows)
    lines = [
        "## Repositories only they emit",
        "",
        f"{len(rows)} of them: **{counts['renamed']} we emit under another "
        f"name**, {counts['dropped']} deliberately dropped, and "
        f"{counts['outstanding']} not matched here. The first two come from "
        "`overrides/names/port_map.toml`, where a rename has to name a 4.0 "
        "repository that exists and reads a section the source read -- name "
        "similarity is not evidence and is refused on its own.",
        "",
        "**The last count is by exported file and `still-to-port.md`'s is by "
        "source file, so the two differ and both are right.** The fork's "
        "exported file is named after its repository *class* and its source "
        "file after a different stem: `DiscoveryRepo.py` holds "
        "`SpelunkingDiscoveryRepo`. Six rows below are that mismatch and are "
        "already emitted -- the four Spelunking tables, the Spelunking "
        "upgrades, and the legend talents -- and one, `FountainCurrencyRepo`, "
        "is not in the fork's tree at all: the consumer's vendored copy is two "
        "repositories newer than `IdleonWikiBot3.0-master`.",
        "",
        "| Repository | | |",
        "| --- | --- | --- |",
    ]
    lines += [f"| `{name}` | {what} | {why} |" for name, what, why in rows]
    lines.append("")
    return lines


def _preamble(
    ours: Side,
    theirs: Side,
    verdicts: dict[str, Verdict],
    version: str,
    source: Source,
) -> list[str]:
    """The stamp and the headline counts."""
    totals = _totals(verdicts)
    return [
        "# The TypeScript export, against the 3.0 bot's",
        "",
        f"**{ours.label}** against **{theirs.label}**. Written by "
        "`core.tools.port.ts_changelog`; do not hand-edit.",
        "",
        f"- Source read: `{source.root}`, newest file **{source.written}**.",
        f"- Our export: **{version}**.",
        "",
        "There are three 3.0-side trees on disk and they are eighteen months "
        "apart, so the path above is part of the answer rather than a detail of "
        "the run. The fork's export was produced from a different build of the "
        "game, so a value that differs below may be one we changed or one the "
        "game changed; this says *what* changed, and "
        "`overrides/names/export_differences.toml` is where a person says which.",
        "",
        "| | ours | theirs |",
        "| --- | ---: | ---: |",
        f"| repositories | {len(ours.repos)} | {len(theirs.repos)} |",
        f"| interfaces | {len(ours.models)} | {len(theirs.models)} |",
        f"| enums | {len(ours.enums)} | {len(theirs.enums)} |",
        f"| interfaces that inherit | {sum(1 for one in ours.models.values() if one.parents)} "
        f"| {sum(1 for one in theirs.models.values() if one.parents)} |",
        f"| rows across every repository | {sum(ours.repos.values()):,} | "
        f"{sum(theirs.repos.values()):,} |",
        "",
        "Of the fields their rows carry, in the repositories both sides emit:",
        "",
        "| | |",
        "| --- | ---: |",
        f"| same name, same values | {totals['kept']} |",
        f"| same name, same text in the other form | {totals['reformatted']} |",
        f"| **same name, different values** | **{totals['changed']}** |",
        f"| renamed, values intact | {totals['renamed']} |",
        f"| renamed, and a difference we made on purpose | {totals['loose']} |",
        f"| value matches too repetitive to trust | {totals['rejected']} |",
        f"| **no counterpart in our rows** | **{totals['gone']}** |",
        f"| only ours | {totals['only_ours']} |",
        "",
    ]


def _totals(verdicts: dict[str, Verdict]) -> dict[str, int]:
    """One count per bucket, across every paired repository."""
    names = (
        "kept",
        "changed",
        "reformatted",
        "renamed",
        "loose",
        "rejected",
        "gone",
        "only_ours",
    )
    return {
        name: sum(len(getattr(one, name)) for one in verdicts.values()) for name in names
    }


def _values_changed(verdicts: dict[str, Verdict]) -> list[str]:
    """Every field that kept its name and changed its values.

    Never truncated. This is the bucket the report exists for, and a reader who
    is told there are 88 and shown 40 has to run the tool again to see the
    rest.
    """
    lines = [
        "## Fields that kept their name and changed their values",
        "",
        "The case no compiler catches on either side. Each is declared in "
        "`overrides/names/export_differences.toml` with a reason, and one that "
        "is not fails `test_export_differences`.",
        "",
    ]
    rows = [
        (name, one, verdict)
        for name, verdict in sorted(verdicts.items())
        for one in verdict.changed
    ]
    if not rows:
        return [*lines[:2], "None.", ""]
    lines += ["| Repository | Field | Rows differing |", "| --- | --- | ---: |"]
    for name, one, verdict in rows:
        lines.append(f"| `{name}` | `{one}` | {verdict.differing.get(one, 0)}/{verdict.rows} |")
    lines.append("")
    for name, one, verdict in rows:
        theirs, mine = verdict.samples.get(one, ("", ""))
        lines += [
            f"### `{name}.{one}`",
            "",
            f"- theirs: `{_clip(theirs)}`",
            f"- ours: `{_clip(mine)}`",
            "",
        ]
    return lines


def _values_gone(verdicts: dict[str, Verdict]) -> list[str]:
    """Every field of theirs this project's rows carry under no name at all."""
    rows = [
        (name, one) for name, verdict in sorted(verdicts.items()) for one in verdict.gone
    ]
    lines = [
        "## Fields of theirs with no counterpart in our rows",
        "",
        f"{len(rows)} of them. A field here is either a rename the value match "
        "could not see, a column that moved to another repository, or a real "
        "loss -- and which it is is declared, not guessed.",
        "",
    ]
    if not rows:
        return [*lines[:2], "None.", ""]
    lines += [f"- `{name}.{one}`" for name, one in rows]
    lines.append("")
    return lines


def _values_renamed(verdicts: dict[str, Verdict]) -> list[str]:
    """Fields whose values reappear on this project's side under another name."""
    rows = [
        (name, was, now, kind)
        for name, verdict in sorted(verdicts.items())
        for kind, pairs in (("same values", verdict.renamed), ("levelled", verdict.loose))
        for was, now in pairs
    ]
    lines = [
        "## Fields renamed, values intact",
        "",
        f"{len(rows)} of them, found by the values rather than by the names, so "
        "a consumer codemods an identifier and nothing else. `levelled` means "
        "the column also carries a difference this project made on purpose -- a "
        "number the game wrote as a string, or a sentinel standing in for a "
        "blank -- and is listed here rather than as a change because the column "
        "is the same column.",
        "",
        "| Repository | Theirs | Ours | Match |",
        "| --- | --- | --- | --- |",
    ]
    lines += [f"| `{name}` | `{was}` | `{now}` | {kind} |" for name, was, now, kind in rows]
    lines.append("")
    return lines


def _values_rejected(verdicts: dict[str, Verdict]) -> list[str]:
    """Value matches on columns too repetitive to be evidence."""
    rows = [
        (name, was, now, distinct)
        for name, verdict in sorted(verdicts.items())
        for was, now, distinct in verdict.rejected
    ]
    lines = [
        "## Value matches too repetitive to trust",
        "",
        f"{len(rows)} of them. A column of two distinct values matches every "
        "other column of two distinct values, so these are not published as "
        "renames -- they are the honest edge of the measurement, and some of "
        "them are real. Each is counted as a field with no counterpart above "
        "only if nothing else claimed it.",
        "",
        "| Repository | Theirs | Ours | Distinct values |",
        "| --- | --- | --- | ---: |",
    ]
    lines += [
        f"| `{name}` | `{was}` | `{now}` | {distinct} |" for name, was, now, distinct in rows
    ]
    lines.append("")
    return lines


def _pairings(verdicts: dict[str, Verdict]) -> list[str]:
    """How each repository's rows were paired, and which could not be."""
    weak = sorted(
        (name, one.how, one.rows)
        for name, one in verdicts.items()
        if one.how in ("none", "position")
    )
    lines = [
        "## How the rows were paired",
        "",
        "By the key each side declares its rows with, never by position. Where "
        "that is unavailable the pairing is named below rather than assumed: "
        "`position` pairs the *n*th row of each and is only reached when the "
        "two are the same length, and `none` means the two repositories do not "
        "hold the same thing -- a structural difference, not a missing field.",
        "",
    ]
    if not weak:
        return [*lines, "Every repository paired by a declared key.", ""]
    lines += ["| Repository | Pairing | Rows |", "| --- | --- | ---: |"]
    lines += [f"| `{name}` | {how} | {rows} |" for name, how, rows in weak]
    lines.append("")
    return lines


def _clip(text: str) -> str:
    """One value, on one line, short enough for a bullet."""
    flat = text.replace("\n", "\\n").replace("`", "'")
    return flat if len(flat) <= WIDTH else flat[: WIDTH - 3] + "..."


def newest_export(root: Path) -> tuple[Path, str]:
    """The most recently written ``exported/<version>/ts``.

    Raises:
        FileNotFoundError: If no version has one.
    """
    found = sorted((one / "ts" for one in paths.listing(root) if (one / "ts").is_dir()), key=lambda one: one.stat().st_mtime)
    if not found:
        raise FileNotFoundError(f"No TypeScript export under {root}.")
    return found[-1], found[-1].parent.name


def resolve(source: Path) -> Path:
    """The ``ts`` directory inside whatever the caller pointed at.

    The fork keeps it at ``exported/ts`` and the consumer vendors it as
    ``data/domain``, so either a checkout or the export itself is accepted.
    """
    if (source / "model").is_dir():
        return source
    return source / "exported" / "ts"


def measure(ours_root: Path, theirs_root: Path) -> dict[str, Verdict]:
    """One verdict per repository both sides emit.

    The fork's files keep the names they had when it was vendored, so each is
    read under its current name: a repository renamed since is still the same
    repository, and its rows are still worth comparing.
    """
    mine = ts_values.read_side(ours_root)
    yours = {
        current_repository(name): rows
        for name, rows in ts_values.read_side(theirs_root).items()
    }
    found: dict[str, Verdict] = {}
    for name in sorted(set(mine) & set(yours)):
        how, pairs = ts_values.join(mine[name], yours[name])
        found[name] = ts_values.compare(
            how, pairs, ours_rows=len(mine[name]), theirs_rows=len(yours[name])
        )
    return found


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help=(
            "The 3.0-side export to read: the consumer's vendored copy at "
            "../idleon-efficiency-main/data/domain, or a 3.0 checkout. NOT "
            "../IdleonWikiBot3.0, which stopped in April 2025."
        ),
    )
    parser.add_argument("--ours", type=Path, help="Our exported/<version>/ts.")
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument(
        "--strict",
        action="store_true",
        help=(
            "Exit non-zero if any difference is undeclared, or any declaration "
            "no longer describes one."
        ),
    )
    arguments = parser.parse_args(argv)

    if arguments.ours is not None:
        mine, version = arguments.ours, arguments.ours.parent.name
    else:
        mine, version = newest_export(paths.EXPORTED_ROOT)
    source = Source(root=resolve(arguments.source), label="3.0")

    ours = read(mine, f"4.0, {version}")
    theirs = read(source.root, source.label)
    verdicts = measure(mine, source.root)
    arguments.out.parent.mkdir(parents=True, exist_ok=True)
    arguments.out.write_text(
        render(ours, theirs, verdicts, version, source), encoding="utf-8"
    )
    totals = _totals(verdicts)
    print(
        f"repositories {len(ours.repos)} against {len(theirs.repos)}, "
        f"{totals['changed']} fields changed, {totals['gone']} with no counterpart"
    )
    complaints = declarations.complaints(verdicts, declarations.load())
    for line in complaints:
        print(f"  {line}")
    print(f"-> {arguments.out}")
    return 1 if complaints and arguments.strict else 0


if __name__ == "__main__":
    raise SystemExit(main())
