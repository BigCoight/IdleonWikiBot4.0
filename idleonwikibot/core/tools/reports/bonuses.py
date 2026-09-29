"""What improves each stat, and everything the grouping does not reach.

Every repository answers *what does this thing do*. This report answers the
question a player actually has -- *what improves this number* -- by reading the
one field of each repository that states an effect and putting the rows under
the bonuses somebody has grouped in ``overrides/names/bonus_topics.toml``.

Three things are printed side by side and all three are the deliverable.

**The index**, one table per bonus, in the wiki's own columns: the row's name,
the repository it came from, and its own words.

**The wiki, both directions.** For each entry the wiki's tab lists, is it found
here; for each row found here, does the wiki list it. A percentage would hide the
only interesting part -- Curviture of the Paw is on the wiki's *Pet Damage* tab
and its own text says `{x Higher Mob Power`, so the wiki reached it by an
inference about the game's arithmetic that no reading of the text supports.

**The residue.** Statements that state an effect and that no bonus reaches:
a count, the repositories they are in, and a sample. A bonus string nobody can
file is a finding, and a topic invented to absorb it would hide it.

The run exits non-zero when a repository field carries text that
``overrides/names/bonus_fields.toml`` does not classify. That is the loud
failure the arrangement is for: a new field has to be read by somebody, not
swept up -- a sweep of the export finds sixteen nobody has looked at, one of
them `StarSignRepo.bonuses[]`, which is where the wiki's own *Pet Damage* star
sign lives.
"""

from __future__ import annotations

import argparse
import collections
import re
from dataclasses import dataclass
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.bonuses.match import Grant, grants
from idleonwikibot.core.bonuses.statements import Statement, gather
from idleonwikibot.models.enums.bonus_route import BonusRoute
from idleonwikibot.repos.overrides import (
    BonusTopic,
    BonusVerdict,
    bonus_fields,
    bonus_topics,
    wiki_bonus_tabs,
)
from idleonwikibot.repos.version import Version

REPORT = paths.REPORTS_ROOT / "bonuses.md"

#: How many unreached statements to print. Enough to see what kind of thing they
#: are, few enough that the section is read rather than scrolled past.
SAMPLE = 30

#: Everything that is not a letter or a digit, for comparing a wiki entry's
#: name against this project's. The wiki writes `Giant's Eye` and the game
#: writes
#: `Giants Eye`; correcting the transcription instead would make it uncheckable
#: against the page.
_LOOSE = re.compile(r"[^a-z0-9]+")


def cell(text: str) -> str:
    """The game's own words, safe to put in a markdown table.

    Only the pipe is touched, and only because it ends a cell. The markers stay:
    a reader checking `+{% Mob Fighting Damage` against `MealINFO` needs to find
    the string the game actually holds, and a tidied one is not that string.
    """
    return text.replace("|", "\\|")


def loose(name: str) -> str:
    """A name with its punctuation and spacing taken out, for comparison."""
    return _LOOSE.sub("", name.lower())


@dataclass(frozen=True, slots=True)
class Check:
    """One wiki tab against this project's own bonus, in both directions."""

    tab: str
    page: str
    read: str
    topic: str
    #: Wiki entries this index reaches, the name it reaches them under, and
    #: whether that pairing is strong enough to reach the export.
    matched: list[tuple[str, str, bool]]
    #: Wiki entries nothing in this index reaches.
    missed: list[str]
    #: Rows this index has that the tab does not list.
    extra: list[Grant]


def check(tabs_topic: str, entries: tuple[str, ...], found: list[Grant]) -> Check:
    """Compare one transcribed tab against the grants for its topic."""
    ours = {loose(grant.name): grant for grant in found}
    matched: list[tuple[str, str, bool]] = []
    missed: list[str] = []
    claimed: set[str] = set()
    for entry in entries:
        wanted = loose(entry)
        hit = next(
            (key for key in ours if key == wanted or key in wanted or wanted in key),
            None,
        )
        if hit is None:
            missed.append(entry)
        else:
            matched.append((entry, ours[hit].name, ours[hit].binds))
            claimed.add(hit)
    return Check(
        tab="",
        page="",
        read="",
        topic=tabs_topic,
        matched=matched,
        missed=missed,
        extra=[grant for key, grant in ours.items() if key not in claimed],
    )


def checks(found: list[Grant]) -> list[Check]:
    """Every transcribed tab, checked against this project's own index."""
    by_topic: dict[str, list[Grant]] = collections.defaultdict(list)
    for grant in found:
        by_topic[grant.topic].append(grant)
    results = []
    for tab in wiki_bonus_tabs():
        one = check(tab.topic, tab.entries, by_topic.get(tab.topic, []))
        results.append(
            Check(
                tab=tab.tab,
                page=tab.page,
                read=tab.read,
                topic=one.topic,
                matched=one.matched,
                missed=one.missed,
                extra=one.extra,
            )
        )
    return results


def unreached(statements: list[Statement], found: list[Grant]) -> list[Statement]:
    """Statements of an effect that no bonus reaches."""
    claimed = {(grant.repository, grant.key) for grant in found}
    return [
        statement
        for statement in statements
        if statement.verdict is BonusVerdict.Effect
        and (statement.repository, statement.key) not in claimed
    ]


def _fields_table() -> list[str]:
    """What each field of each repository was read as."""
    table = bonus_fields()
    counted = collections.Counter(one.verdict.value for one in table.values())
    lines = [
        "## What each field is",
        "",
        f"**{len(table)} (repository, field) pairs across "
        f"{len({one.repository for one in table.values()})} repositories**, every"
        " one of them read by a person. The unit is the pair and never the"
        " repository: `SpecificItemRepo` writes `effect` at four paths and it"
        " means a sentence at one, a machine key at another and a statistic's"
        " name at a third.",
        "",
        "| Verdict | Pairs |",
        "| --- | ---: |",
    ]
    lines += [f"| {name} | {count} |" for name, count in counted.most_common()]
    lines.append("")
    return lines


def _coverage_table(
    statements: list[Statement], found: list[Grant], topics: tuple[BonusTopic, ...]
) -> list[str]:
    """How much of what the game states any bonus reaches."""
    binding = [grant for grant in found if grant.binds]
    routes = collections.Counter(grant.route.value for grant in found)
    left = unreached(statements, found)
    return [
        "## Coverage",
        "",
        "| | |",
        "| --- | ---: |",
        f"| statements of an effect | {len(statements)} |",
        f"| bonuses grouped | {len(topics)} |",
        f"| rows placed under one | {len(binding)} |",
        f"| by the game's own key | {routes.get(BonusRoute.Key.value, 0)} |",
        f"| by a hand-written phrase | {routes.get(BonusRoute.Phrase.value, 0)} |",
        f"| proposed by a word match | {routes.get(BonusRoute.Word.value, 0)} |",
        f"| statements no bonus reaches | {len(left)} |",
        "",
    ]


def _wiki_section(results: list[Check]) -> list[str]:
    """The wiki's tabs against this project's, both directions, entry by entry."""
    lines = ["## The wiki's own tabs, both directions", ""]
    for one in results:
        lines += [
            f"### {one.tab}",
            "",
            f"`{one.page}`, read {one.read}. The tab lists"
            f" **{len(one.matched) + len(one.missed)}**; we reach"
            f" **{len(one.matched)}** of them and hold **{len(one.extra)}** it does"
            " not.",
            "",
            "| The wiki lists | We found it as |",
            "| --- | --- |",
        ]
        lines += [
            f"| {entry} | {ours}{'' if binds else ' *(proposed only)*'} |"
            for entry, ours, binds in one.matched
        ]
        lines += [f"| {entry} | **nothing** |" for entry in one.missed]
        lines.append("")
        if one.extra:
            lines += [
                "| We hold | From | In its own words |",
                "| --- | --- | --- |",
            ]
            lines += [
                f"| {grant.name} | `{grant.repository}` | {cell(grant.text)} |"
                for grant in sorted(one.extra, key=lambda one: one.name)
            ]
            lines.append("")
    return lines


def _index(found: list[Grant], topics: tuple[BonusTopic, ...]) -> list[str]:
    """One table per bonus, in the wiki's own columns."""
    by_topic: dict[str, list[Grant]] = collections.defaultdict(list)
    for grant in found:
        if grant.binds:
            by_topic[grant.topic].append(grant)
    lines = [
        "## The index",
        "",
        "One table per bonus, in the columns the wiki uses: what the row is"
        " called, which of the game's systems it is in, and **its own words**."
        " The substitution markers are left in -- what number goes where depends"
        " on the row's columns and the player's level, and a filled-in number"
        " would be a plausible value in place of a real one.",
        "",
    ]
    for topic in topics:
        rows = sorted(by_topic.get(topic.id, []), key=lambda one: one.name)
        lines += [f"### {topic.name}", ""]
        keys = ", ".join(f"`{key}`" for key in topic.keys) or "none"
        lines += [
            f"*{topic.group}.* {topic.reason}. The game's own keys for it: {keys}.",
            "",
        ]
        if not rows:
            lines += ["Nothing in the export reaches this bonus.", ""]
            continue
        lines += ["| Name | Category | Description |", "| --- | --- | --- |"]
        lines += [
            f"| {row.name} | `{row.repository}` | {cell(row.text)} |" for row in rows
        ]
        lines.append("")
    return lines


def _proposals(found: list[Grant]) -> list[str]:
    """The word route's queue, which never reaches the export."""
    weak = sorted(
        (grant for grant in found if not grant.binds),
        key=lambda one: (one.topic, one.repository, one.key),
    )
    lines = [
        "## Proposed, and not exported",
        "",
        f"**{len(weak)}** pairings reached only by the bonus's name appearing,"
        " word for word, in the row's text. Nobody has said these two wordings"
        " are one bonus, so they are printed here and go no further.",
        "",
    ]
    if not weak:
        return [*lines, "None.", ""]
    lines += ["| Bonus | Row | From | In its own words |", "| --- | --- | --- | --- |"]
    lines += [
        f"| {grant.topic} | {grant.name} | `{grant.repository}` | {cell(grant.text)} |"
        for grant in weak
    ]
    lines.append("")
    return lines


def _residue(statements: list[Statement], found: list[Grant]) -> list[str]:
    """What states an effect and lands under no bonus."""
    left = unreached(statements, found)
    where = collections.Counter(statement.repository for statement in left)
    lines = [
        "## What nothing classifies",
        "",
        f"**{len(left)} statements** state an effect and no bonus reaches them."
        " That is the honest shape of this: 33 bonuses is a start on a game with"
        " hundreds, and the count is published rather than absorbed into the"
        " nearest-looking heading.",
        "",
        "| Repository | Statements |",
        "| --- | ---: |",
    ]
    lines += [f"| `{name}` | {count} |" for name, count in where.most_common(15)]
    lines += ["", f"A sample of {min(SAMPLE, len(left))}:", ""]
    lines += [
        f"- `{statement.repository}` **{statement.name}** -- {cell(statement.text)}"
        for statement in left[:SAMPLE]
    ]
    lines.append("")
    return lines


def _duplicates(found: list[Grant]) -> list[str]:
    """Rows two repositories both publish, which land on a page twice.

    Not a fault of the grouping and not fixed here. Three repositories republish
    another's rows -- `TalentRepo` nests `TalentDetailRepo`, `OrionFeatherRepo`
    repeats `OrionUpgradeRepo`, and `SpecificItemRepo.cardData` repeats
    `CardRepo` -- so a bonus reached through both shows the same talent twice.
    Counting it is the honest thing to do until somebody decides which of the
    two is the one to publish.
    """
    seen: dict[tuple[str, str, str], set[str]] = {}
    for grant in found:
        if grant.binds:
            seen.setdefault(
                (grant.topic, loose(grant.name), grant.text), set()
            ).add(grant.repository)
    twice = {pair: where for pair, where in seen.items() if len(where) > 1}
    pairs = collections.Counter(
        " and ".join(sorted(where)) for where in twice.values()
    )
    return [
        "## The same row twice",
        "",
        f"**{len(twice)}** rows appear on a bonus's table under two repositories"
        " with identical text. The export publishes some rows in two places --"
        " `TalentRepo` nests `TalentDetailRepo`, `OrionFeatherRepo` repeats"
        " `OrionUpgradeRepo` -- and this index inherits that rather than picking"
        " a winner.",
        "",
        "| Published by | Rows |",
        "| --- | ---: |",
        *[f"| {where} | {count} |" for where, count in pairs.most_common()],
        "",
    ]


def _unclassified(unknown: dict[tuple[str, str], int]) -> list[str]:
    """Fields nobody has read, which is a failure of the override file."""
    if not unknown:
        return []
    lines = [
        "## Unclassified fields",
        "",
        f"**{len(unknown)} field(s) carry text and no entry in"
        " `overrides/names/bonus_fields.toml` says what they are.** They were not"
        " read. Somebody opens each one, decides, and writes it down.",
        "",
        "| Repository | Field | Strings |",
        "| --- | --- | ---: |",
    ]
    lines += [
        f"| `{repo}` | `{path}` | {count} |"
        for (repo, path), count in sorted(unknown.items())
    ]
    lines.append("")
    return lines


def render(
    label: str,
    statements: list[Statement],
    found: list[Grant],
    topics: tuple[BonusTopic, ...],
    unknown: dict[tuple[str, str], int],
) -> str:
    """The whole page, in the order a reader needs it."""
    return (
        "\n".join(
            [
                f"# What improves this -- {label}",
                "",
                "The game states what a thing *does*, one row at a time, and"
                " nowhere states what improves any one number. This is that,"
                " assembled: every row of every repository whose text says it"
                " grants a bonus somebody has named.",
                "",
                *_unclassified(unknown),
                *_coverage_table(statements, found, topics),
                *_fields_table(),
                *_wiki_section(checks(found)),
                *_index(found, topics),
                *_duplicates(found),
                *_proposals(found),
                *_residue(statements, found),
            ]
        )
        + "\n"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20d")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    topics = bonus_topics()
    sweep = gather(version)
    found = grants(sweep.statements, topics)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        render(args.version, sweep.statements, found, topics, sweep.unclassified),
        encoding="utf-8",
    )

    binding = sum(1 for grant in found if grant.binds)
    print(f"{'statements':22} {len(sweep.statements):>5}")
    print(f"{'bonuses':22} {len(topics):>5}")
    print(f"{'rows placed':22} {binding:>5}")
    print(f"{'proposed only':22} {len(found) - binding:>5}")
    print(f"{'unreached':22} {len(unreached(sweep.statements, found)):>5}")
    for one in checks(found):
        print(
            f"{one.tab:22} {len(one.matched):>5} of "
            f"{len(one.matched) + len(one.missed)} found, {len(one.extra)} extra"
        )
    if sweep.unclassified:
        print(f"{'unclassified fields':22} {len(sweep.unclassified):>5}")
    print(f"written to {args.out}")
    return 1 if sweep.unclassified else 0


if __name__ == "__main__":
    raise SystemExit(main())
