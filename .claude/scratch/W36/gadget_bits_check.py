"""The gadget build's bit figures against the game's NotateNumber(x, "Bits"), run in node.

Takes the build's `BIT_LADDER`, `bitFigure` and `bitColour` as built, with
`Module:BitDisplay/bits.json` as `BITS`, writes every amount `bits_check.py`
checks and compares each with that script's copy of the game's function.

    python .claude/scratch/W36/gadget_bits_check.py
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    gadget = load("build_gadget").build()
    check = load("bits_check")
    start, stop = gadget.index("\tvar BIT_LADDER"), gadget.index("\tvar bits = function")
    bits = (HERE.parents[2] / "wiki" / "Module_BitDisplay_bits.json").read_text(encoding="utf-8")
    script = (f"var BITS = {bits};\n{gadget[start:stop]}\n"
              f"var amounts = {json.dumps(check.AMOUNTS)};\n"
              "console.log(JSON.stringify(amounts.map(function (a) { var c = bitColour(a);"
              " return bitFigure(c[1]) + ' ' + BITS[c[0]].name; })));")
    said = json.loads(subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True).stdout)
    bad = [(a, s, check.game(a)) for a, s in zip(check.AMOUNTS, said, strict=True) if s != check.game(a)]
    for amount, got, game in bad:
        print(f"{amount!r}: gadget {got}, game {game}")
    print(f"{len(said)} amounts, {len(bad)} disagree")


if __name__ == "__main__":
    main()
