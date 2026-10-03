"""W26's changes to subject modules: a quantity is written before its item
(`1x Crimson String`, decision 3), as replacements that each must occur
exactly once in the live text.

    apply(module, text) -> the changed text

Run alone, it reads each live module and writes its draft beside this file
(Module_<name>_sandbox.lua) and the live text it was built on
(live_Module_<name>.lua).
"""

import sys
from pathlib import Path

HERE = Path(__file__).parent

CHANGES = {
    "Anvil": [
        (
            "costs[#costs + 1] = '{{ItemDisplay|' .. cost.item .. '}} ' .. T.amount(cost.quantity)",
            "costs[#costs + 1] = T.amount(cost.quantity) .. 'x {{ItemDisplay|' .. cost.item .. '}}'",
        ),
    ],
    "Events": [
        (
            "    return label .. ' ' .. T.amount(quantity) .. 'x'",
            "    return T.amount(quantity) .. 'x ' .. label",
        ),
        (
            "prizes[#prizes + 1] = '{{Icons|Ribbon Rank ' .. rank .. '|text=Ribbon Rank ' .. rank .. '}} 1x'",
            "prizes[#prizes + 1] = '1x {{Icons|Ribbon Rank ' .. rank .. '|text=Ribbon Rank ' .. rank .. '}}'",
        ),
        (
            "prizes[#prizes + 1] = item(given.name) .. ' ' .. T.amount(given.quantity) .. 'x'",
            "prizes[#prizes + 1] = T.amount(given.quantity) .. 'x ' .. item(given.name)",
        ),
    ],
    "Dungeon": [
        (
            "lines[#lines + 1] = '* ' .. part.item .. ' x' .. T.amount(part.count) end",
            "lines[#lines + 1] = '* ' .. T.amount(part.count) .. 'x ' .. part.item end",
        ),
        (
            "cells = { item = '{{ItemDisplay|' .. part.item .. '}} ' .. T.amount(part.count) .. 'x' } }",
            "cells = { item = T.amount(part.count) .. 'x {{ItemDisplay|' .. part.item .. '}}' } }",
        ),
    ],
}


def apply(module: str, text: str) -> str:
    for old, new in CHANGES[module]:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"Module:{module}: expected one occurrence, found {count}:\n{old}")
        text = text.replace(old, new, 1)
    return text


if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[2]))
    from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

    w = Wiki(DEFAULT_API)
    for name in CHANGES:
        live = w.read(f"Module:{name}")
        (HERE / f"live_Module_{name}.lua").write_text(live, encoding="utf-8", newline="\n")
        (HERE / f"Module_{name}_sandbox.lua").write_text(apply(name, live), encoding="utf-8", newline="\n")
        print(name, "draft written")
