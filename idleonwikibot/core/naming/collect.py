"""Run every subject's routes and build the whole verdict table.

This is the derived half of the store, and it is derived on purpose. The hand
store under ``overrides/names/`` holds what a **person** wrote -- a confirmation,
a rejection, a name transcribed by hand -- and nothing else; everything a route
works out is computed here, every run, from the bundle and the corpus.

The alternative was writing 2,079 ``unreachable`` rows into the hand-edited
files. That would have made "every row carries a verdict" literally true of the
TOML and would also have put a machine's output into 22 files a person is invited
to edit, where the next regeneration has to merge around it. Deriving instead
means twenty-one of those twenty-two files are written by nothing at all, which
is a stronger guarantee than a careful merge.

**Nothing here promotes anything.** Where a person has spoken -- ``confirmed`` or
``rejected`` -- their word replaces the derived judgement rather than being
averaged with it, and where they have not, the verdict is ``proposed`` or
``unreachable`` and never anything else.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.logic.rules import RuleRecord
from idleonwikibot.core.naming.subjects import (
    asset_families,
    dispatch_keys,
    logic_inputs,
    save_slots,
    section_indexes,
    spans,
    unread_tables,
)
from idleonwikibot.core.naming.verdicts import Row, Tally, tally
from idleonwikibot.core.save.evidence import Corpus, load_corpus
from idleonwikibot.paths import SAVES_ROOT
from idleonwikibot.repos.version import Version


@dataclass
class Table:
    """Every subject's rows, and the split per subject."""

    version: str
    rows: list[Row] = field(default_factory=list)

    @property
    def subjects(self) -> list[str]:
        seen: list[str] = []
        for row in self.rows:
            if row.subject not in seen:
                seen.append(row.subject)
        return seen

    def of(self, subject: str) -> list[Row]:
        return [row for row in self.rows if row.subject == subject]

    def tallies(self) -> list[Tally]:
        return [tally(subject, self.of(subject)) for subject in self.subjects]

    def queue(self) -> list[Row]:
        """The review queue: proposals only, worst first.

        A confirmed row is answered, a rejected row was answered, and an
        unreachable row has nothing to answer. What is left is the only thing a
        person can act on, and :attr:`Row.score` decides what they see first.
        """
        proposals = [row for row in self.rows if row.verdict.value == "proposed"]
        return sorted(proposals, key=lambda row: (-row.score, row.subject, row.key))


def _saves(known: Version) -> Corpus | None:
    """The real saves, where this checkout has them.

    Optional on purpose. They are evidence this project did not produce and
    cannot produce again, so a checkout without them still runs every route --
    it only loses the corroboration a save's length gives an alignment, and says
    so by scoring those proposals lower rather than by failing.
    """
    try:
        return load_corpus(SAVES_ROOT, known)
    except (FileNotFoundError, OSError):
        return None


def build(
    version: str,
    source: bytes,
    rules: dict[str, RuleRecord],
    *,
    sections: set[str] | None = None,
    fork: Path | None = None,
) -> Table:
    """Every unnamed thing in the game, with a verdict on each.

    Args:
        version: The build these are measured on. Printed, and used to read the
            extracted sections the ragged-index and unread-table subjects need.
        source: That build's bundle, as bytes.
        rules: Its deciphered corpus.
        sections: Section names to consider, or ``None`` to read them off the
            extracted directory.
        fork: The 3.0 tree, if the unread-table subject should say which tables
            were within its reach. Optional; the subject runs without it.

    Returns:
        Every subject's rows in one table. Nothing is sorted: the review view
        orders, and a caller wanting a report orders differently.
    """
    from idleonwikibot.core.extract.indexes import find_indirect_slots
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.core.extract.manifest import read_manifest
    from idleonwikibot.core.tools.assets.asset_families import (
        already_named,
        families,
        find_sites,
        match_repositories,
    )
    from idleonwikibot.core.tools.reports import index_atlas, unread_sections

    formulas = [record.formula for record in rules.values()]
    known = Version(version, strict=False)
    if sections is None:
        sections = {path.stem for path in known.sections_root.joinpath(version).glob("*.json")}

    table = Table(version=version)
    table.rows += save_slots.collect(source, formulas, known, _saves(known))

    entries = index_atlas.build(source, sections)
    table.rows += section_indexes.collect(entries, formulas)

    table.rows += spans.collect(formulas, find_indirect_slots(parse(source)).spans)

    table.rows += logic_inputs.collect(rules)

    assets = read_manifest(source)
    found = families(assets, "assets/data")
    find_sites(source, found)
    match_repositories(found, known)
    table.rows += asset_families.collect(found, already_named(known))

    covered = {name.split(".", 1)[0] for name in rules}
    table.rows += dispatch_keys.collect(source, covered)

    by_rule = unread_tables.readers({k: v.formula for k, v in rules.items()})
    table.rows += unread_tables.collect(unread_sections.gather(version, fork), by_rule)

    return table
