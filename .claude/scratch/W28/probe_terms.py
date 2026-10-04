"""List the terms a cost rule reads, binding each to 0 in turn. Reads only.

    python .claude/scratch/W28/probe_terms.py Summoning:UpgCost ...
"""

from __future__ import annotations

import gzip
import re
import sys
from pathlib import Path

from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule

BUNDLE = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz")


class Zero(float):
    """0, which can also be indexed (a game attribute's rows), giving 0 again."""

    def __getitem__(self, key: object) -> Zero:
        return Zero(0)

    def get(self, key: object, default: object = None) -> Zero:
        return Zero(0)


def main() -> None:
    data = gzip.decompress(BUNDLE.read_bytes())
    tree = parse(data)
    for pair in sys.argv[1:]:
        block, key = pair.split(":")
        records, _ = read_facts(tree, data, (rules_fact("p", block, (key,), "p"),))
        rule = records["p"]["rules"][key]
        bindings: dict[str, object] = {name: Zero(0) for name in re.findall(r'getGameAttribute\("(\w+)"\)', rule["expression"])}
        for _ in range(60):
            try:
                value = run_rule(rule["expression"], rule["inputs"], [0, 0], bindings)
                break
            except RuleRefused as error:
                found = re.search(r"`(.+?)` is not bound", str(error))
                if not found:
                    value = f"refused: {error}"
                    break
                print("   unbound:", str(error)[:160])
                bindings[found.group(1)] = 0
        print(f"{block}.{key}: {sorted(bindings)} -> {value}")


if __name__ == "__main__":
    main()
