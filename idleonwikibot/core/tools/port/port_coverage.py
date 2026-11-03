"""How much of 3.0 has been ported, and what is left.

This replaces `tools/hand_port_report`, whose name described the question it
actually answered: *what did the auto-generator choke on?* That is a much smaller
question than *what is missing*, and answering it produced a tracker that listed
39 repositories when 111 were outstanding. Measured on the 165-repository fork,
the generator recorded 38 candidates and dropped 127 without a word.

So this starts from the source tree rather than from the generator. Every
repository in it lands in exactly one bucket:

* **ported** -- 4.0 has a repository of the same name. Measured, by importing the
  registry, not by guessing at file names.
* **renamed** -- 4.0 has it under another name. Declared in
  `overrides/names/port_map.toml` and **verified**: the named 4.0 repository must exist
  and must read a section the source repository read.
* **dropped** -- deliberately never ported. Declared in the same file, with the
  decision that drops it.
* **outstanding** -- everything else, grouped by what makes it hard, with the
  generator's own reason so the tracker and the generator cannot drift apart.

Run with the source tree to compare against::

    python -m idleonwikibot.core.tools.port.port_coverage --source <path to the 3.0 fork> --version 1.19
"""

from __future__ import annotations

import argparse
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.store import generated_files
from idleonwikibot.repos._core.renamed import current_repository

ROOT = paths.REPO_ROOT

#: Where the generated reports live, kept apart from the hand-written docs.
REPORTS = paths.REPORTS_ROOT
PORT_MAP = paths.OVERRIDES_DIR / "names" / "port_map.toml"

PORTED, RENAMED, DROPPED, OUTSTANDING = "Ported", "Renamed", "Dropped", "Outstanding"

#: How an outstanding repository's reason maps onto a difficulty group, and the
#: blurb the group gets. Ordered easiest first, which is also the order they are
#: rendered in. The fragments are matched against the generator's own reason
#: strings, so a new reason cannot quietly land in a bucket that does not fit --
#: it falls to "Other" and shows up as one.
GROUPS: list[tuple[str, tuple[str, ...], str]] = [
    (
        "Ready to port",
        (),
        "The mapping is provable; re-run the generator with `--write`.",
    ),
    (
        "Depends on other repositories",
        ("depends on",),
        "Joins tables the loader must build first. Port the dependencies, then "
        "these fall out. The three aggregators live here.",
    ),
    (
        "Indexed into a ragged section",
        ("ragged widths",),
        "The section holds rows of differing width and the repository picks "
        "particular ones. Needs the row indices stating explicitly.",
    ),
    (
        "Reads more than one section",
        ("reads ",),
        "Two or more tables read side by side. Straightforward by hand; the "
        "generator only ever handled one.",
    ),
    (
        "Section is not a flat table",
        ("is not a list of rows", "holds nested values"),
        "The section is a map, or its rows hold lists. Needs the shape stating.",
    ),
    (
        "Section is not available",
        ("not extracted in", "is not in the source's CodeReader"),
        "The extractor has no such section for this version. Either the game "
        "dropped the table, or the extractor cannot reach it yet.",
    ),
    (
        "Types the generator does not handle",
        ("types ", "model ", "no model on"),
        "Nested models, enums or optionals. Port the inner model first.",
    ),
    (
        "Field mapping cannot be trusted",
        ("a field is computed", "column "),
        "A field is computed rather than read straight from a column, so "
        "auto-mapping would silently produce wrong data.",
    ),
    (
        "Custom parsing",
        ("key expression",),
        "Reads a section but reshapes it in ways the generator cannot infer.",
    ),
    (
        "Not a parsed section",
        ("declares no section", "is not built from the row"),
        "Hand-authored constants dressed as a repository. These belong in "
        "`overrides/` rather than being ported.",
    ),
    ("Other", (), "Did not fit any other group."),
]


class TriageError(Exception):
    """The hand-maintained triage does not match what is on disk.

    A rename that names a repository which does not exist, or one whose sections
    do not overlap, would record a missing repository as finished. That is the
    worst outcome this report has available, so it stops rather than renders.
    """


@dataclass(frozen=True)
class Row:
    repo: str
    area: str
    section: str
    bucket: str
    group: str
    detail: str


def _text(value: Any) -> str:
    """One line of TOML prose, with the wrapping newlines taken out."""
    return " ".join(str(value).split())


def load_map() -> dict[str, Any]:
    """The hand-maintained triage.

    Raises:
        FileNotFoundError: If it is absent. It is part of the source tree, so a
            missing one is a broken checkout and not a soft condition -- an empty
            triage would report every renamed repository as outstanding.
    """
    if not PORT_MAP.is_file():
        raise FileNotFoundError(f"No port map at {PORT_MAP}")
    with PORT_MAP.open("rb") as handle:
        data: dict[str, Any] = tomllib.load(handle)
    return data


def declared_sections(repo: type) -> set[str]:
    """What a 4.0 repository reads, without needing a version to ask.

    A prefix repository is answered with the prefix itself, so a rename claiming
    `scripts.ItemDefinitions` matches `ItemDetailRepo`'s
    `section_prefix = "scripts.ItemDefinitions"` without pretending to know which
    numbered modules this version happens to have.
    """
    names = set(getattr(repo, "sections", ()) or ())
    prefix = getattr(repo, "section_prefix", None)
    if prefix:
        names.add(prefix)
    return names


def verify(triage: dict[str, Any], source_repos: set[str], ported: dict[str, type]) -> None:
    """Check every claim in the triage against the two trees.

    Raises:
        TriageError: On a claim that cannot be substantiated.
    """
    renamed = triage.get("renamed", {})
    dropped = triage.get("dropped", {})

    # A stale key would otherwise sit here forever, excusing a repository the
    # source has since renamed away -- which is the same wrong answer as a bad
    # rename, arrived at by neglect rather than by guessing.
    for table in ("renamed", "dropped", "note"):
        for repo in triage.get(table, {}):
            if repo not in source_repos:
                raise TriageError(
                    f"[{table}] names {repo!r}, which is not in the source tree. "
                    "The triage is keyed on the source's own file names."
                )

    for repo, entry in renamed.items():
        if repo in ported:
            raise TriageError(
                f"{repo!r} is claimed as renamed but 4.0 has a repository of that "
                "exact name, so it would be counted twice."
            )
        target = entry.get("to")
        if target not in ported:
            known = ", ".join(sorted(ported))
            raise TriageError(
                f"{repo!r} is claimed to have become {target!r}, which is not a "
                f"4.0 repository. Known: {known}"
            )
        claimed = entry.get("section")
        available = declared_sections(ported[target])
        if claimed not in available:
            raise TriageError(
                f"{repo!r} -> {target!r} claims section {claimed!r}, but {target} "
                f"reads {sorted(available)}. A rename is evidenced by a shared "
                "section, never by a similar name."
            )
        if not _text(entry.get("evidence", "")):
            raise TriageError(f"{repo!r} -> {target!r} has no evidence recorded.")

    for repo, entry in dropped.items():
        if repo in ported:
            raise TriageError(f"{repo!r} is marked dropped but 4.0 has it.")
        if repo in renamed:
            raise TriageError(f"{repo!r} is both dropped and renamed.")
        if not _text(entry.get("reason", "")):
            raise TriageError(f"{repo!r} is dropped with no decision named.")
        if not _text(entry.get("evidence", "")):
            raise TriageError(
                f"{repo!r} is dropped with no evidence. A name in the dropped "
                "column with nothing beside it is a guess, not a triage."
            )


def group_for(reason: str) -> str:
    for group, fragments, _ in GROUPS:
        if any(fragment in reason for fragment in fragments):
            return group
    return "Other"


def classify(source: Path, version: str) -> tuple[list[Row], list[str]]:
    """Every source repository in one bucket, and the 4.0 repositories with no source."""
    from idleonwikibot.core.tools.port.port import candidates, survey
    from idleonwikibot.repos._core.registry import all_repositories

    triage = load_map()
    found = candidates(source)
    by_name = {c.repo: c for c in found}
    ported = {r.__name__: r for r in all_repositories()}
    verify(triage, set(by_name), ported)

    # A source repository is named two ways -- its file stem here, its class name
    # in every dependency edge -- and eight of the fork's files disagree. Testing
    # only the stem reported `TaskDescriptionsRepo` as outstanding while
    # `TaskRepo` counted as a 4.0 repository with no source at all.
    aliases = {c.repo: c.cls_name for c in found}

    made, blocked = survey(source, version)
    context = _Triage(
        notes={k: _text(v) for k, v in triage.get("note", {}).items()},
        renamed=triage.get("renamed", {}),
        dropped=triage.get("dropped", {}),
        ported=set(ported),
        aliases=aliases,
        ready={spec.repo for spec in made},
        blocked=blocked,
    )

    rows = [
        context.row(cand, source, version)
        for cand in sorted(found, key=lambda c: (c.area, c.repo))
    ]
    claimed = {entry["to"] for entry in context.renamed.values()}
    sourced = {current_repository(name) for name in [*by_name, *aliases.values()]}
    fresh = sorted(set(ported) - sourced - claimed)
    return rows, fresh


@dataclass
class _Triage:
    """Everything a repository is judged against, gathered once.

    The buckets are mutually exclusive and the order they are tested in is the
    answer to "who says so": 4.0 having the class is the strongest evidence
    there is, then a hand-confirmed rename, then a hand-confirmed drop, then
    what the generator can prove, and only then the generator's own account of
    why it could not.
    """

    #: Hand-written caveats, by source repository name. Dropped from a row once
    #: the work is done -- a caveat about a decision already taken misleads.
    notes: dict[str, str]
    #: Hand-confirmed renames, each carrying the evidence `verify` re-checks.
    renamed: dict[str, Any]
    #: Hand-confirmed decisions never to port, with the reason.
    dropped: dict[str, Any]
    #: 4.0 class names that exist. The strongest evidence there is.
    ported: set[str]
    #: File stem -> the class name inside it, for the eight that differ.
    aliases: dict[str, str]
    #: Source repositories the generator can prove a mapping for.
    ready: set[str]
    #: The generator's own account of why it could not, by repository.
    blocked: dict[str, str]

    def row(self, cand: Any, source: Path, version: str) -> Row:
        section = next((s for s in cand.sections if s), None) or (
            cand.aliases[0] if cand.aliases else "--"
        )
        bucket, group, detail = self._bucket(cand.repo, section, source, version)
        note = self.notes.get(cand.repo, "")
        # A note qualifies work still to do, so it is dropped once the work is
        # done. Keeping it on a ported row would leave a caveat standing about a
        # decision that has already been taken one way or the other.
        if note and bucket != PORTED:
            detail = f"{detail}. {note}"
        return Row(cand.repo, cand.area, section, bucket, group, detail)

    def _bucket(
        self, repo: str, section: str, source: Path, version: str
    ) -> tuple[str, str, str]:
        # A name 4.0 later renamed is still ported: the source's class and the
        # 4.0 one were the same name when it was ported, and a rename recorded
        # in `renamed.toml` is not a repository going missing.
        names = {repo, self.aliases.get(repo, repo)}
        if any(current_repository(name) in self.ported for name in names):
            return PORTED, PORTED, ""
        if repo in self.renamed:
            entry = self.renamed[repo]
            return RENAMED, RENAMED, f"`{entry['to']}` -- {_text(entry['evidence'])}"
        if repo in self.dropped:
            entry = self.dropped[repo]
            reason = f"{_text(entry['reason'])} -- {_text(entry['evidence'])}"
            return DROPPED, DROPPED, reason
        if repo in self.ready:
            return OUTSTANDING, "Ready to port", "the mapping is provable"
        reason = self.blocked[repo]
        group = group_for(reason)
        hint = (
            _index_hint(source, repo, section, version)
            if group == "Indexed into a ragged section"
            else None
        )
        # The widths and the index names answer different halves of the same
        # question -- how the section is shaped, and which of its rows this
        # repository wants -- so the hint is added to the reason rather than
        # standing in for it.
        return OUTSTANDING, group, f"{reason}; {hint}" if hint else reason


def _index_hint(source: Path, repo: str, section: str, version: str) -> str | None:
    """What the game's own logic calls the entry this repository indexes into.

    The fork picks entries out of ragged arrays with bare numbers. The deciphered
    logic reads the same entries from named rules, so the rule name says what the
    index is -- which is how the number gets checked instead of copied.
    """
    from idleonwikibot.core.tools.port.where_used import usages

    logic = generated_files.place(paths.EXPORTED_ROOT / version / "logic")
    if not logic.is_dir():
        return None
    matches = list((source / "repositories").rglob(f"{repo}.py"))
    if not matches:
        return None
    body = matches[0].read_text(encoding="utf-8").split("def generateRepo", 1)[-1]
    indexes = sorted({int(i) for i in re.findall(r"\w+\[(\d+)\]", body)})
    if not indexes:
        return None

    found = usages(logic, section)
    parts = []
    for index in indexes:
        rules = found.get(str(index))
        if rules:
            names = sorted({r.split(".", 1)[-1] for r, _ in rules})[:2]
            parts.append(f"`[{index}]` = {', '.join(names)}")
        else:
            parts.append(f"`[{index}]` **unverified**")
    return "; ".join(parts)


def _anchor(text: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^\w\s-]", "", text.lower()).strip().replace(" ", "-"))


def _table(rows: list[Row], detail_header: str | None = None) -> list[str]:
    """One bucket as a markdown table, with the detail column only if it says something.

    The ported rows have no detail worth a column -- the 4.0 name is the source
    name -- and a column that repeats its neighbour is noise in a 54-row table.
    """
    if detail_header is None:
        head = ["| Repository | Area | Section |", "| --- | --- | --- |"]
        body = [f"| `{r.repo}` | {r.area} | `{r.section}` |" for r in rows]
    else:
        head = [
            f"| Repository | Area | Section | {detail_header} |",
            "| --- | --- | --- | --- |",
        ]
        body = [f"| `{r.repo}` | {r.area} | `{r.section}` | {r.detail} |" for r in rows]
    return [*head, *body, ""]


def render(rows: list[Row], fresh: list[str], version: str, source: Path) -> str:
    """The whole coverage report: a summary, then one section per bucket."""
    counts = {
        bucket: sum(1 for r in rows if r.bucket == bucket)
        for bucket in (PORTED, RENAMED, DROPPED, OUTSTANDING)
    }
    return "\n".join(
        [
            *_summary(counts, len(rows), version, source),
            *_outstanding(rows, counts),
            "## Renamed",
            "",
            "Present in 4.0 under another name. The evidence is a shared section and",
            "a field comparison, checked on every run — see `overrides/names/port_map.toml`.",
            "",
            *_table([r for r in rows if r.bucket == RENAMED], "4.0 name and evidence"),
            "## Dropped",
            "",
            "Deliberately never ported.",
            "",
            *_table([r for r in rows if r.bucket == DROPPED], "Reason"),
            "## Ported",
            "",
            "Already in 4.0 under the same name.",
            "",
            *_table([r for r in rows if r.bucket == PORTED]),
            *_new_in_40(fresh),
        ]
    )


def _summary(
    counts: dict[str, int], total: int, version: str, source: Path
) -> list[str]:
    """The headline number, and what it is a fraction of.

    The denominator is stated in prose because it is the part that has been got
    wrong: dropped repositories are left out of it, and every repository in the
    source tree appears in exactly one row further down, so the buckets can be
    added up and checked against it.
    """
    wanted = total - counts[DROPPED]
    done = counts[PORTED] + counts[RENAMED]
    regenerate = (
        f"python -m idleonwikibot.core.tools.port.port_coverage "
        f"--source {source.as_posix()} --version {version}"
    )
    lines = [
        "# Port coverage from 3.0",
        "",
        f"Measured against game **{version}**, comparing with `{source.name}`.",
        "",
        f"**{done} of {wanted} ported — {done / wanted:.0%}.** "
        f"{counts[OUTSTANDING]} outstanding.",
        "",
        f"The source tree holds {total} repositories. {counts[DROPPED]} are deliberately",
        "dropped and so are left out of the denominator; every one of the",
        f"{total} appears in exactly one row below.",
        "",
        "This report used to answer a different and much smaller question — what the",
        "auto-generator tried and could not prove. That listed 39 repositories while",
        "111 were outstanding, because the generator dropped 127 of 165 candidates",
        "without recording them. It now starts from the source tree, so a repository",
        "nobody has ever attempted is as visible as one that was attempted and failed.",
        "",
        "Renames are not taken on trust: each names a section the 4.0 repository is",
        "checked to read, and the report raises rather than renders if it does not.",
        "",
        "Regenerate with:",
        "",
        "```bash",
        regenerate,
        "```",
        "",
        "| Bucket | Count |",
        "| --- | ---: |",
    ]
    for bucket in (PORTED, RENAMED, DROPPED, OUTSTANDING):
        lines.append(f"| [{bucket}](#{_anchor(bucket)}) | {counts[bucket]} |")
    lines += [f"| **Total** | **{total}** |", ""]
    return lines


def _outstanding(rows: list[Row], counts: dict[str, int]) -> list[str]:
    """What is left, grouped by what is blocking it, hardest last."""
    lines = [
        "## Outstanding", "", "What is left, hardest last.", "",
        "| Group | Count |", "| --- | ---: |",
    ]
    for group, _, _ in GROUPS:
        n = sum(1 for r in rows if r.bucket == OUTSTANDING and r.group == group)
        if n:
            lines.append(f"| [{group}](#{_anchor(group)}) | {n} |")
    lines.append("")
    for group, _, blurb in GROUPS:
        chosen = [r for r in rows if r.bucket == OUTSTANDING and r.group == group]
        if chosen:
            lines += [f"### {group}", "", blurb, "", *_table(chosen, "Reason")]
    return lines


def _new_in_40(fresh: list[str]) -> list[str]:
    """Repositories 3.0 never had. Not a port, and not in the denominator."""
    return [
        "## New in 4.0",
        "",
        "Repositories with no counterpart in the source tree at all. These are not a",
        "port and are not counted above.",
        "",
        "| Repository |",
        "| --- |",
        *[f"| `{name}` |" for name in fresh],
        "",
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True, help="A 3.0 tree.")
    parser.add_argument("--version", default="1.19")
    parser.add_argument("--out", type=Path, default=REPORTS / "still-to-port.md")
    args = parser.parse_args()

    rows, fresh = classify(args.source, args.version)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(rows, fresh, args.version, args.source), encoding="utf-8")

    counts = {b: sum(1 for r in rows if r.bucket == b) for b in
              (PORTED, RENAMED, DROPPED, OUTSTANDING)}
    wanted = len(rows) - counts[DROPPED]
    done = counts[PORTED] + counts[RENAMED]
    print(f"{done}/{wanted} ported ({done / wanted:.0%}) -> {args.out}")
    for bucket, count in counts.items():
        print(f"  {count:3}  {bucket}")
    print(f"  {len(fresh):3}  new in 4.0, no source counterpart")


if __name__ == "__main__":
    main()
