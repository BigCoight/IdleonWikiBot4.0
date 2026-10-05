"""Module:BitDisplay's draft against the game's NotateNumber(x, "Bits"), rendered on the wiki, saving nothing.

The draft is sent through TemplateSandbox with Module:BitDisplay/bits.json
inline in place of its mw.loadJsonData (TemplateSandbox takes one page). Each
amount is written by the module and by :func:`game`, a line-for-line copy of
the game's function, and every disagreement is printed.

    python .claude/scratch/W36/bits_check.py
"""

from __future__ import annotations

import html
import json
import math
import re
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

WIKI = Path(__file__).resolve().parents[3] / "wiki"
COLOURS = [one["name"] for one in json.loads((WIKI / "Module_BitDisplay_bits.json").read_text(encoding="utf-8"))]


def get_log(x: float) -> float:
    return math.log(max(x, 1)) / 2.30259


def game(x: float) -> str:
    """NotateNumber(x, "Bits") from N.js 49a106e5ea60, with the glyph as its colour's name."""
    k = 0
    for _ in range(5):
        if x > 1e18:
            x /= 1e18
            k += 1
    f = math.floor

    def js(v: float) -> str:
        """A number as JavaScript concatenates it."""
        v = float(v)
        return str(int(v)) if v.is_integer() and abs(v) < 1e21 else repr(v)

    ladder = [(1e4, lambda v: js(f(v))), (1e5, lambda v: js(f(v / 100) / 10) + "K"),
              (1e6, lambda v: js(f(v / 1e3)) + "K"), (1e7, lambda v: js(f(v / 1e4) / 100) + "M"),
              (1e8, lambda v: js(f(v / 1e5) / 10) + "M"), (1e9, lambda v: js(f(v / 1e6)) + "M"),
              (1e10, lambda v: js(f(v / 1e7) / 100) + "B"), (1e11, lambda v: js(f(v / 1e8) / 10) + "B"),
              (1e12, lambda v: js(f(v / 1e9)) + "B"), (1e13, lambda v: js(f(v / 1e10) / 100) + "T"),
              (1e14, lambda v: js(f(v / 1e11) / 10) + "T"), (1e15, lambda v: js(f(v / 1e12)) + "T"),
              (1e16, lambda v: js(f(v / 1e13) / 100) + "Q"), (1e17, lambda v: js(f(v / 1e14) / 10) + "Q"),
              (1e18, lambda v: js(f(v / 1e15)) + "Q")]
    for limit, write in ladder:
        if x < limit:
            return f"{write(x)} {COLOURS[k]}"
    p = f(get_log(x))
    return f"{js(f(x / math.pow(10, p) * 100) / 100)}e{p} {COLOURS[k]}"


AMOUNTS = [0, 1, 5.66, 452.6, 9999, 10000, 12345, 15555.31, 99999, 100000, 999999, 1110.3, 1305362.4,
           57232140.0, 123175900000.0, 4542083000000.0, 1.95955e15, 2.216659e17, 9.99e17, 1e18, 1.0000001e18,
           2.74308e19, 1.0538478e22, 7.669573e21, 2.864435e33, 5.5e35, 1.5e36, 1.201224e45, 6.1496e56,
           9.999e64, 9.999e68, 9.999e72, 9.999e80, 9.999e84, 1e90, 2.5e107, 1e108, 1.00001e108, 3.3e125, 4.2e140]


def draft() -> str:
    module = (WIKI / "Module_BitDisplay.lua").read_text(encoding="utf-8")
    inline = "mw.text.jsonDecode(" + json.dumps((WIKI / "Module_BitDisplay_bits.json").read_text(encoding="utf-8")) + ")"
    old = "mw.loadJsonData('Module:BitDisplay/bits.json')"
    assert module.count(old) == 1
    return module.replace(old, inline)


def main() -> None:
    w = Wiki(DEFAULT_API)
    text = "\n".join(f"<li>{{{{#invoke:BitDisplay|main|{a!r}}}}}</li>" for a in AMOUNTS)
    got = w._call({"action": "parse", "format": "json", "text": "<ul>" + text + "</ul>", "contentmodel": "wikitext",
                   "prop": "text", "disablelimitreport": "1", "templatesandboxtitle": "Module:BitDisplay",
                   "templatesandboxtext": draft(), "templatesandboxcontentmodel": "Scribunto"}, post=True)
    out = got["parse"]["text"]["*"]
    errors = out.count('class="error"') + out.count("scribunto-error")
    items = re.findall(r"<li>(.*?)</li>", out, re.S)
    bad = 0
    for amount, item in zip(AMOUNTS, items, strict=True):
        short = re.sub(r"<[^>]+>", "", re.sub(r'<span class="mw-default-size".*?</span>', "", item)).strip()
        colour = re.search(r"Gaming_Bits_-_(\w+)\.png", item)
        said = f"{html.unescape(short)} {colour.group(1) if colour else '?'}"
        tip = re.search(r'data-simple-tooltip="([^"]*)"', item)
        mark = "" if said == game(amount) else "   <-- game: " + game(amount)
        bad += bool(mark)
        print(f"{amount!r:>16}  {said:>16}  hover {tip.group(1) if tip else '-':>40}{mark}")
    print(f"{len(items)} amounts, {bad} disagree, {errors} errors")


if __name__ == "__main__":
    main()
