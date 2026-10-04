"""Run a test that reads a new rules fact against the 1.22 bundle, before the facts pass has.

A rules fact added on this branch is in no extracted facts section until
`extract --facts-only` runs on the main checkout. This reads the facts the
branch declares straight from the archived 1.22 bundle and hands them to the
named tests in place of `game_rules`. Reads only.

    python .claude/scratch/W28/check_cost_rules.py
"""

from __future__ import annotations

import gzip
from pathlib import Path

import pytest

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.table_rules import VAULT_COST
from idleonwikibot.repos import code_rules
from idleonwikibot.repos.version import Version

BUNDLE = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz")
SECTIONS = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
FACTS = (VAULT_COST,)


def main() -> None:
    data = gzip.decompress(BUNDLE.read_bytes())
    records, refused = read_facts(parse(data), data, FACTS)
    if refused:
        raise SystemExit(f"refused: {refused}")

    def rules(_repo: object, fact: str) -> dict[str, code_rules.GameRule] | None:
        record = records.get(fact)
        if record is None:
            return None
        return {key: code_rules.GameRule(name=f"{record['block']}.{key}", inputs=tuple(one.get("inputs", ())),
                                         statements=tuple(one.get("statements", ())), expression=one["expression"])
                for key, one in record["rules"].items()}

    import tests.test_cost_formula as module
    module.game_rules = rules  # type: ignore[assignment]
    version = Version("1.22", sections_root=SECTIONS)
    for name in ("test_every_vault_cost_formula_is_the_games_rule",):
        try:
            getattr(module, name)(version)
        except pytest.skip.Exception as error:
            raise SystemExit(f"skipped: {error}") from error
        print("passed", name)


if __name__ == "__main__":
    main()
