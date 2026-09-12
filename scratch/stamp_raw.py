"""The raw data line behind the two stamps whose columns the wiki disputes."""

from __future__ import annotations

import html as H
import pathlib
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

WIKI = Wiki(DEFAULT_API)
SECTIONS = pathlib.Path(
    "C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
repo = Source.for_version(Version("1.21", sections_root=SECTIONS)).repo(ItemDetailRepo)

for key, page in (("StampC5", "Gold Ball Stamp"), ("StampB10", "Cool Diggy Tool Stamp"),
                  ("StampA1", "Sword Stamp")):
    one = repo.get(key)
    block = getattr(one, "described", None) or one
    line = None
    for attr in ("desc_line1", "descLine1"):
        got = getattr(block, attr, None)
        if got:
            line = got
            break
    if line is None:
        d = one.model_dump(by_alias=True)
        line = (d.get("described") or {}).get("descLine1")
    values = str(line).split(",")
    print(f"===== {key}  ({page})")
    print(f"   raw: {line}")
    for at in (10, 11):
        print(f"   values[{at}] = {values[at]!r}" if at < len(values) else f"   values[{at}] missing")
    got = WIKI.read(page) or ""
    import re
    m = re.search(r"\{\{stampdata\|(.*?)\}\}", got, re.I | re.S)
    if m:
        args = dict(a.split("=", 1) for a in m.group(1).split("|") if "=" in a)
        print(f"   wiki i10={args.get('i10')!r}  i11={args.get('i11')!r}")
