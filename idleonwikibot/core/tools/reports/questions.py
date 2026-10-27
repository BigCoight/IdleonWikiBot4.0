"""Generate the list of questions about Legends of Idleon's own data.

Four kinds of question, all about things nothing in the shipped data can name:

* **Numbered save slots** -- the deciphered logic reads ``save.<Container>[<N>]``
  for 55 containers, and 52 of those are not any table the game ships, so nothing
  can name what slot ``N`` holds. Only the person who wrote the save format can.
* **Ragged section indices** -- entries of a section whose rows differ in width,
  where a repository needs a particular entry and nothing in the game names it.
  ``overrides/names/section_indexes/`` and ``reports/unknown-indexes.md`` already do
  the finding; this shows the actual row at each one, with its width and its
  already-named neighbours, so the question is answerable at a glance.
* **Unreached ragged entries** -- an entry of a ragged section that nothing
  reads, that nothing has named, and that holds only numbers, so it cannot name
  itself either. None of the three naming routes applies, which is why these are
  the one place the entry's own values are printed: the numbers are the whole
  question. Entries full of words are excluded on purpose -- those say what they
  are, and an unnamed one is unfinished work here rather than a question.
* **Unnamed columns** -- a column of a section that is read but that nothing
  names, so the field reading it is called ``x1`` rather than something invented.
  Swept out of the models by :mod:`core.tools.reports.unnamed_columns`, and asked per column
  of a section rather than per field here: the section name and the column
  number are the game's own words, and the field name is not.
* **Written questions** -- the one kind nothing sweeps. Some findings are not
  about a column of a table and are not about a slot of a save, and nothing in
  the bundle holds the answer, so no sweep can raise them: what
  ``Qindicator6.png`` means is a picture's meaning. They are written by hand in
  ``overrides/tables/written_questions.toml``, and a **regeneration keeps every
  one of them**, which is what the file is for -- a question that lives in a
  note somewhere is a question nobody sends.

The output, ``reports/questions-for-the-developer.md``, is for the person who wrote
the game and has never heard of this project. So it may use the game's own
section names, index numbers, values and call-site counts -- and nothing else.
No repository or module name, no file path under this project, no task or
decision number, and no first person doing project work. ``check_vocabulary``
is the
guard: it is run on the rendered text before anything is written, and the same
check is pinned as a test, because this is the one rule the whole document
exists to keep.

Answers persist across regeneration two ways, both reusing an existing
mechanism rather than inventing a new one for this task alone:

* a ragged index dropped from ``reports/unknown-indexes.md`` once
  ``overrides/names/section_indexes/`` names it -- the loop ``core.tools.reports.index_atlas``
  already closes;
* a save container recorded in ``overrides/names/save_containers.toml`` -- new for
  this task, same shape as the other override files.

The three shipped-name containers (``Research``, ``TowerInfo``, ``DungItems``)
are reported but never answered from their own section: `docs/architecture.md`
found that route produces confident wrong labels on well-behaved-looking data,
so the shared name is shown as a caveat, not used as an override key.

Everything the public document must not say -- which outstanding repositories
an answer would unblock -- is real and worth keeping, so the same analysis pass
also writes ``reports/questions-internal.md`` for this project's own use.

**The tool is three modules and this is the one that is the document.** The
sweeps that find what to ask are :mod:`question_finders`, the sections that put
each finding into the game author's own words are :mod:`question_renderers`,
and what is here is the order of the sections, the two documents they build,
and ``main``. A twelfth kind of question is a sweep there, a section there, and
one line of each renderer list below.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.logic.rules import load_rules
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.tools.reports import question_finders as finders
from idleonwikibot.core.tools.reports.question_finders import (
    ActorPicture,
    RaggedIndex,
    SaveContainer,
    StripedBlock,
    UnnamedRow,
    UnreachedRow,
    UnreadCurve,
    WrittenQuestion,
    actor_pictures,
    port_sections,
    ragged_indexes,
    save_containers,
    striped_blocks,
    unnamed_rows,
    unnamed_spans,
    unreached_rows,
    unread_curves,
    unwritten_keys,
    written_questions,
)
from idleonwikibot.core.tools.reports.question_renderers import (
    actor_picture_question,
    check_vocabulary,
    public_preamble,
    ragged_index_question,
    row_preview,
    save_slot_question,
    span_question,
    striped_block_question,
    unnamed_column_question,
    unnamed_row_question,
    unreached_row_question,
    unread_curve_question,
    unwritten_key_question,
    written_question,
)
from idleonwikibot.core.tools.reports.unnamed_columns import (
    SectionColumns,
    nested_placeholders,
    unnamed_columns,
)
from idleonwikibot.repos._core.overrides import (
    save_verdicts,
)


def render_public(
    containers: dict[str, SaveContainer],
    ragged: list[RaggedIndex],
    columns: list[SectionColumns],
    rows: list[UnnamedRow],
    version: str,
    unwritten: list[tuple[str, str]] | None = None,
    spans: list[tuple[str, int, int, int]] | None = None,
    blocks: list[StripedBlock] | None = None,
    kinds: list[ActorPicture] | None = None,
    unreached: list[UnreachedRow] | None = None,
    curves: list[UnreadCurve] | None = None,
    written: list[WrittenQuestion] | None = None,
) -> str:
    """The document sent to the game's developer.

    Ten derived questions and the hand-written ones, and one rule that
    outranks all of them: the document must be readable
    by someone who has never seen this project. `check_vocabulary` refuses the
    document rather than shipping one full of words only this project uses,
    which is why
    this raises rather than warns.

    Raises:
        ValueError: If the finished text uses this project's own vocabulary.
    """
    verdicts = save_verdicts()
    open_containers = {name: c for name, c in containers.items() if name not in verdicts}
    lines = [
        *public_preamble(version),
        *save_slot_question(open_containers),
        *ragged_index_question(ragged),
        *unnamed_column_question(columns),
        *unnamed_row_question(rows),
        *unwritten_key_question(unwritten or []),
        *span_question(spans or []),
        *striped_block_question(blocks or []),
        *actor_picture_question(kinds or []),
        *unreached_row_question(unreached or []),
        *unread_curve_question(curves or []),
        *written_question(written if written is not None else written_questions()),
    ]
    text = "\n".join(lines)
    bad = check_vocabulary(text)
    if bad:
        raise ValueError(
            f"The public question list uses this project's own vocabulary: {bad}"
        )
    return text


def render_internal(
    containers: dict[str, SaveContainer],
    ragged: list[RaggedIndex],
    columns: list[SectionColumns],
    version: str,
) -> str:
    """The same two questions, for this project rather than for the developer.

    Free to use this project's own vocabulary, and to say which repository each
    answer would unblock -- both of which would be noise in the document that
    goes out, and neither of which is worth losing.
    """
    verdicts = save_verdicts()
    open_containers = {n: c for n, c in containers.items() if n not in verdicts}
    unshipped = {n: c for n, c in open_containers.items() if not c.shipped}
    by_section = port_sections(finders.REPORTS / "still-to-port.md")

    lines = [
        "# Save-slot and ragged-index questions -- internal notes",
        "",
        "What the public question list at `reports/questions-for-the-developer.md`",
        "deliberately leaves out: which outstanding repositories an answer would",
        "affect. Computed from the same pass over the deciphered logic, so the two",
        "documents cannot drift apart. Not for the developer -- this names this",
        "project's own repositories.",
        "",
        f"Build `{version}`. **{len(verdicts)}** save containers already answered "
        f"({', '.join(sorted(f'{n}={v.verdict}' for n, v in verdicts.items())) or 'none'}).",
        "",
        "## Save containers still open",
        "",
    ]
    for name, container in sorted(unshipped.items(), key=lambda kv: -kv[1].sites):
        repos = by_section.get(name)
        note = f" -- read by {', '.join(sorted(repos))}" if repos else ""
        lines.append(
            f"- `{name}`: {container.sites} sites, {len(container.slots)} slots{note}"
        )
    lines += ["", "## Ragged indices still open", ""]
    for entry in sorted(ragged, key=lambda e: (e.section, e.index)):
        repos = list(by_section.get(entry.section, []))
        note = f" -- unblocks {', '.join(sorted(repos))}" if repos else ""
        lines.append(f"- `{entry.section}[{entry.index}]`{note}")
        if entry.row is not None:
            lines.append(f"  - w{entry.width}: `{row_preview(entry.row)}`")
    lines.extend(_internal_columns(columns))
    return "\n".join(lines)


def _internal_columns(columns: list[SectionColumns]) -> list[str]:
    """Which repository and field each unnamed column is read by.

    The half the public document cannot carry. A repository name is this
    project's word and `check_vocabulary` refuses a document that uses one, so
    the mapping from `x7` back to a column lives here -- computed in the same
    pass, so the two documents cannot come to describe different columns.
    """
    readers = [site for one in columns for column in one.columns for site in column.sites]
    total = sum(len(one.columns) for one in columns)
    lines = [
        "",
        "## Unnamed columns still open",
        "",
        f"**{len(readers)}** placeholder fields across "
        f"**{len({site.repo for site in readers})}** repositories, on "
        f"**{total}** distinct columns of **{len(columns)}** sections. Asked per "
        f"column, because a column two models both read is one question and not "
        f"two.",
        "",
        "The sampled values live here rather than in the public document. The "
        "person that one is written for wrote the tables, so naming a table and "
        "pointing at a position is the whole question; the person reading this "
        "one is trying to work out what the column is, and needs to see it.",
        "",
    ]
    for one in columns:
        lines += [f"### `{one.section}`", ""]
        for column in one.columns:
            who = ", ".join(f"{site.qualified} ({site.repo})" for site in column.sites)
            sample = ", ".join(f"`{value}`" for value in column.sample)
            lines.append(f"- {column.address} -- {who}")
            if sample:
                lines.append(f"  - {sample}")
        lines.append("")
    nested = nested_placeholders()
    if nested:
        count = sum(len(names) for names in nested.values())
        lines += [
            "### Not asked about",
            "",
            f"**{count}** more placeholder fields sit on **{len(nested)}** model(s) "
            f"no repository declares as its own, and none of them is one column of "
            f"a section's rows -- `StampData` unpacks a comma-packed description "
            f"line, and `PostOfficeUpgrade` is one slot of a group that repeats "
            f"three times along its row. Counted here rather than made into a "
            f"question that would have to invent an address:",
            "",
        ]
        for model, names in sorted(nested.items()):
            lines.append(f"- `{model}`: {', '.join(names)}")
        lines.append("")
    return lines


def newest_read() -> str:
    """The newest build this tool can read, for a run that names none.

    **A default that is a build number somebody typed once goes stale in
    silence**: the document says which build it was measured on, so a stale
    default publishes an honest sentence about the wrong patch. The newest
    build with both extracted sections and exported logic is what a run means
    by "now", and it is worked out here rather than written down.

    Build order is not label order -- `1.19` is newer than `2.35`, because the
    game was renumbered -- so the archive's own order decides, and the newest
    entry it holds that is also on disk wins.

    Raises:
        FileNotFoundError: If nothing on disk can be read. Refused rather than
            defaulted, because a guess here names a patch in a document that
            goes to somebody outside this project.
    """
    held = [
        entry.label
        for entry in Archive().in_build_order()
        if (finders.SECTIONS / entry.label).is_dir() and (finders.EXPORTED / entry.label).is_dir()
    ]
    if not held:
        raise FileNotFoundError(
            "No build has both extracted sections and exported logic, so there "
            "is nothing to measure. Name one with --version."
        )
    return held[-1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--version",
        help="The build to measure. Default: the newest one on disk.",
    )
    parser.add_argument(
        "--saves",
        type=Path,
        default=paths.SAVES_ROOT,
        help="Real cloud saves, for the keys nothing in the game writes.",
    )
    args = parser.parse_args()
    if args.version is None:
        args.version = newest_read()
    print(f"measuring build {args.version}")

    rules = load_rules(args.version, finders.EXPORTED)
    containers = save_containers(rules, args.version)
    ragged = ragged_indexes(args.version)
    columns = unnamed_columns(args.version, finders.SECTIONS)
    rows = unnamed_rows(args.version)
    unwritten = unwritten_keys(args.version, args.saves)

    spans = unnamed_spans(rules)
    blocks = striped_blocks(args.version)
    kinds = actor_pictures(args.version)
    unreached = unreached_rows(args.version)
    curves = unread_curves(args.version)

    public = render_public(
        containers,
        ragged,
        columns,
        rows,
        args.version,
        unwritten,
        spans,
        blocks,
        kinds,
        unreached,
        curves,
        written_questions(),
    )
    internal = render_internal(containers, ragged, columns, args.version)

    (finders.REPORTS / "questions-for-the-developer.md").write_text(public, encoding="utf-8")
    (finders.REPORTS / "questions-internal.md").write_text(internal, encoding="utf-8")

    verdicts = save_verdicts()
    unshipped = sum(
        1 for c in containers.values() if not c.shipped and c.name not in verdicts
    )
    print(f"ids with no shipped display name      : {len(rows)}")
    print(f"save containers with a numbered slot : {len(containers)}")
    print(f"  not a shipped section, still open   : {unshipped}")
    print(f"  answered                            : {len(verdicts)}")
    print(f"ragged indices still unidentified     : {len(ragged)}")
    print(f"ragged entries no route reaches       : {len(unreached)}")
    print(f"save keys the game never writes       : {len(unwritten)}")
    print(f"stretches holding a table's rows again : {len(blocks)}")
    print(f"kinds of thing on a map with no picture named : {len(kinds)}")
    fields = sum(len(c.sites) for s in columns for c in s.columns)
    print(
        f"unnamed columns                       : "
        f"{sum(len(s.columns) for s in columns)} in {len(columns)} sections"
    )
    print(f"  read by placeholder fields          : {fields}")
    print("-> reports/questions-for-the-developer.md")
    print("-> reports/questions-internal.md")


if __name__ == "__main__":
    main()
