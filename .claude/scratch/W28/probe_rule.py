"""Print cost branches' rules from the 1.22 bundle: inputs and expression. Reads only.

    python .claude/scratch/W28/probe_rule.py Summoning:VaultUpgCost ArcaneType:ArcaneUpgCost ...
"""

from __future__ import annotations

import gzip
import sys
from pathlib import Path

from idleonwikibot.core.extract.facts import block_body, find_definitions
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.rule_expressions import rules_fact

BUNDLE = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/archive/bundles/49a106e5ea60.js.gz")


def main() -> None:
    data = gzip.decompress(BUNDLE.read_bytes())
    tree = parse(data)
    definitions = find_definitions(tree)
    for pair in sys.argv[1:]:
        block, key = pair.split(":")
        body = block_body(tree, data, block, definitions)
        assert body is not None, block
        rule = rules_fact("probe", block, (key,), "probe").read(body, data)["rules"][key]
        print(f"### {block}.{key} inputs={rule.get('inputs')} statements={len(rule.get('statements') or [])}")
        for one in rule.get("statements") or []:
            print("  stmt:", one[:600])
        print("  expr:", rule["expression"][:2500])


if __name__ == "__main__":
    main()
