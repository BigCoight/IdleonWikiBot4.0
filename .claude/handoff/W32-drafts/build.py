"""Writes the sandbox module: the five draft modules and three draft data pages in one, so nothing live is read or changed.

Run from the worktree's root with PYTHONPATH set to it: build.py <build> <folder>; module.lua is written in the folder.
"""

from __future__ import annotations

import pathlib
import sys

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.account.daily_gifts import DailyGifts
from idleonwikibot.subjects.all_systems.royal_guardian import RoyalGuardian
from idleonwikibot.subjects.world_7.research import Research

BUILD, FOLDER = sys.argv[1], pathlib.Path(sys.argv[2])
SUBJECTS = (DailyGifts, RoyalGuardian, Research)
FILES = {"GameTable": "GameTable", "Max Level": "Max_Level", "DailyGifts": "DailyGifts", "RoyalGuardian": "RoyalGuardian", "Research": "Research"}
TABLES = {"DailyGifts": "plushies", "RoyalGuardian": "statues", "Research": "lenses"}


def quoted(text: str) -> str:
    level = "="
    while f"]{level}]" in text:
        level += "="
    return f"[{level}[\n{text}]{level}]"


out = ["-- A sandbox copy of the plushie, Royal Statue and lens tables with their drafts; nothing else reads it.\n",
       "local live, DRAFTS, DATA, held = require, {}, {}, {}\n"]
for name, file in FILES.items():
    out.append(f"DRAFTS['Module:{name}'] = function(require)\n{pathlib.Path(f'wiki/Module_{file}.lua').read_text(encoding='utf-8')}\nend\n")
source = Source.for_version(Version(BUILD))
for subject in SUBJECTS:
    page = subject(source, BUILD).page().text
    out.append(f"DATA['Module:{subject.__name__}/data.json'] = {quoted(page)}\n")
out.append("""local read = mw.loadJsonData
mw.loadJsonData = function(title)
    if not DATA[title] then return read(title) end
    if type(DATA[title]) == 'string' then DATA[title] = mw.text.jsonDecode(DATA[title]) end
    return DATA[title]
end
local function drafted(name)
    if not DRAFTS[name] then return live(name) end
    held[name] = held[name] or DRAFTS[name](drafted)
    return held[name]
end
local p = {}
""")
out += [f"function p.{table}(frame) return drafted('Module:{name}').{table}(frame) end\n" for name, table in TABLES.items()]
out.append("return p\n")
(FOLDER / "module.lua").write_text("".join(out), encoding="utf-8", newline="\n")
