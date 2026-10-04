"""Print one cost branch's rule from the 1.22 bundle: inputs, expression, and the terms it reads.

    python .claude/scratch/W28/probe_rule.py Summoning VaultUpgCost
"""

from __future__ import annotations

import gzip
import sys
from pathlib import Path

from idleonwikibot.core.extract.facts import block_body, find_definitions
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule

BUNDLE = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz")


def main() -> None:
    block, key = sys.argv[1], sys.argv[2]
    data = gzip.decompress(BUNDLE.read_bytes())
    tree = parse(data)
    body = block_body(tree, data, block, find_definitions(tree))
    assert body is not None
    record = rules_fact("probe", block, (key,), "probe").read(body, data)
    rule = record["rules"][key]
    print("inputs:", rule.get("inputs"))
    print("statements:", rule.get("statements"))
    print("expression:", rule["expression"][:3000])
    bindings: dict[str, object] = {}
    for _ in range(40):
        try:
            print("value:", run_rule(rule["expression"], rule.get("inputs", ()), [0, 0], bindings))
            break
        except RuleRefused as error:
            print("refused:", error)
            break


if __name__ == "__main__":
    main()
