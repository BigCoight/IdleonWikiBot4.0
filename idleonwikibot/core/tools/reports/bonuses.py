"""What feeds each stat, and every term of the formulas that reaches no row.

``StatBonusRepo`` follows each stat's formula to the rows its terms read. This
prints what it found and, more usefully, what it did not: every term with no
row, grouped by the kind of term and the reason, so the next entry of
``overrides/names/bonus_terms.toml`` is the largest group at the top.

Three reasons, and they ask for different work:

``no source``     no entry describes the term. Either a source nobody has
                  written down or a working term (``[[working]]``) nobody has
                  listed.
``no row``        an entry describes it and no row of its repository has the
                  key: the repository dropped the row, or the formula reads a
                  row the game has not shipped.
``computed key``  the key is computed while the game runs and names no row.

A ``DNSM`` field no entry describes and that no code fact fills is a value the
game computes elsewhere without a name in its data; those are listed for the
developer in ``reports/questions-for-the-developer.md``'s own terms.
"""

from __future__ import annotations

import argparse
import collections
import re
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonus
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo

REPORT = paths.REPORTS_ROOT / "bonuses.md"

#: A term's family: the call and its dispatch key, or the ``DNSM`` field.
_FAMILY = re.compile(r"^(DNSM\.\w+|save\.\w+|\w+\('?\w*)")


def family(term: str) -> str:
    """``Holes('B_UPG``, ``DNSM.AlchVials``: the kind of term, without its key."""
    found = _FAMILY.match(term)
    return found.group(1).rstrip("'") if found else term


def render(label: str, stats: list[StatBonus]) -> str:
    """The whole page, in the order a reader needs it."""
    grants = sum(len(one.grants) for one in stats)
    reasons = collections.Counter(term.reason for one in stats for term in one.unresolved)
    groups: collections.Counter[tuple[str, str]] = collections.Counter(
        (term.reason, family(term.term)) for one in stats for term in one.unresolved
    )
    systems = collections.Counter(grant.repository for one in stats for grant in one.grants)
    lines = [
        f"# What feeds each stat -- {label}",
        "",
        "Each stat is a rule of the game's code in which two or more terms read"
        " game rows. Its grants are the rows those terms read, found by the key"
        " the game reads them by.",
        "",
        "| | Count |",
        "| --- | ---: |",
        f"| stats | {len(stats)} |",
        f"| named (`stat_names.toml`) | {sum(1 for one in stats if one.name)} |",
        f"| grants | {grants} |",
        *(f"| unresolved: {reason} | {count} |" for reason, count in sorted(reasons.items())),
        "",
        "## Unresolved terms, by kind",
        "",
        "| Terms | Reason | Kind |",
        "| ---: | --- | --- |",
        *(f"| {count} | {reason} | `{name}` |" for (reason, name), count in groups.most_common()),
        "",
        "## Grants, by system",
        "",
        "| Grants | Repository |",
        "| ---: | --- |",
        *(f"| {count} | {name} |" for name, count in systems.most_common()),
        "",
        "## Stats",
        "",
        "| Stat | Name | Grants | Includes | Unresolved |",
        "| --- | --- | ---: | --- | ---: |",
        *(
            f"| `{one.id}` | {one.name or ''} | {len(one.grants)} | "
            f"{', '.join(f'`{x}`' for x in one.includes)} | {len(one.unresolved)} |"
            for one in stats
        ),
    ]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.22")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    stats = StatBonusRepo.load(version).as_list
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(args.version, stats), encoding="utf-8")
    print(f"{'stats':22} {len(stats):>5}")
    print(f"{'grants':22} {sum(len(one.grants) for one in stats):>5}")
    print(f"{'unresolved':22} {sum(len(one.unresolved) for one in stats):>5}")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
