"""Every factor of every stat and of the functions that consume it: a source, not a bonus, or unmapped.

:mod:`repos.plumbing.bonus_index.stat_coverage` sorts the factors; this prints the
unmapped ones grouped by the named stat they reach, then the counts, and writes
``--cases`` (the test's exception list) when asked.
"""

from __future__ import annotations

import argparse
import collections
from collections.abc import Callable
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_coverage import (
    UNMAPPED,
    Factor,
    stat_coverage,
    unmapped,
)
from idleonwikibot.repos.plumbing.bonus_index.stat_lists import stat_names

REPORT = paths.REPORTS_ROOT / "stat-coverage.md"


class _Arguments(argparse.Namespace):
    version: str
    sections_root: Path
    out: Path
    cases: Path | None


def render(label: str, factors: list[Factor]) -> str:
    """The page: the counts, then each stat's unmapped factors."""
    names = stat_names()
    kinds = collections.Counter(one.kind for one in factors)
    by_stat: dict[str, list[Factor]] = collections.defaultdict(list)
    for one in factors:
        if one.kind == UNMAPPED:
            for stat in one.stats:
                by_stat[stat].append(one)
    lines = [
        f"# Every stat's factors -- {label}",
        "",
        "| Kind | Factors |",
        "| --- | ---: |",
        *(f"| {kind} | {count} |" for kind, count in sorted(kinds.items())),
        f"| rules with an unmapped factor | {len(unmapped(factors))} |",
        "",
        "## Unmapped, by stat",
    ]
    for stat in sorted(sorted(by_stat), key=_size(by_stat)):
        lines += ["", f"### `{stat}` {names.get(stat, '')}".rstrip(), "",
                  "| Read in | Term | Why |", "| --- | --- | --- |"]
        lines += [f"| `{one.rule}`{' (consumer)' if one.consumer else ''} | `{one.term}` | {one.why} |"
                  for one in sorted(by_stat[stat], key=_key)]
    return "\n".join(lines) + "\n"


def _size(by_stat: dict[str, list[Factor]]) -> Callable[[str], int]:
    """Largest first."""
    def size(stat: str) -> int:
        return -len(by_stat[stat])
    return size


def _key(factor: Factor) -> str:
    return factor.key


def cases(factors: list[Factor]) -> str:
    """The exception list: each rule's unmapped factors, with their count."""
    lines = ["# The unmapped factors each rule may still hold (`tests/test_stat_coverage.py`). Only falls.", ""]
    for rule, keys in sorted(unmapped(factors).items()):
        lines += [f'["{rule}"]', f"count = {len(keys)}", "factors = ["]
        lines += [f"    {_quoted(key)}," for key in sorted(keys)]
        lines += ["]", ""]
    return "\n".join(lines)


def _quoted(text: str) -> str:
    return "'" + text + "'" if '"' in text and "'" not in text else '"' + text.replace('"', '\\"') + '"'


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    parser.add_argument("--cases", type=Path, help="also write the exception list here")
    args = parser.parse_args(argv, namespace=_Arguments())
    factors = stat_coverage(StatBonusRepo.load(Version(args.version, args.sections_root)))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(render(args.version, factors), encoding="utf-8")
    if args.cases is not None:
        args.cases.write_text(cases(factors), encoding="utf-8")
    for kind, count in sorted(collections.Counter(one.kind for one in factors).items()):
        print(f"{kind:14} {count:>6}")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
