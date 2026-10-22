"""Article drafts: the hand-written lists and rows the generated data now draws, removed on the live text."""
import json
import re
import sys

#: The articles to build, by title; every one where none is named.
WANTED = sys.argv[1:]

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

w = Wiki(DEFAULT_API)
out = {}


def patch(title, pairs):
    if WANTED and title not in WANTED:
        return
    live = w.read(title)
    text = live
    for old, new in pairs:
        assert text.count(old) == 1, (title, old[:70])
        text = text.replace(old, new, 1)
    name = title.replace(":", "_")
    open(f"live-{name}.txt", "w", encoding="utf-8").write(live)
    open(f"draft-{name}.txt", "w", encoding="utf-8").write(text)
    out[title] = (len(live), len(text))


patch("Divinity", [
("""* Innate - +% Div EXP
* {{ClassIcon|Elemental Sorcerer|y}} [[Elemental Sorcerer#Gods Chosen Children|Gods Chosen Children talent]] - +% damage
* {{Skillicon|Sneaking}} [[Jade Emporium]] - {1 + 0.05 per God Rank}x higher Blessing bonus
* [[Coral Kid]] - {1 + 0.2 × level ÷ (25 + level)}x Class EXP per God Rank, multiplied together (level: Coral Kid's upgrade) """,
"""{{#invoke:Divinity|godRanks}}"""),
])

worlds = w.read("Worlds") if not WANTED or "Worlds" in WANTED else ""
rows = re.findall(r"(\{\{#invoke:Worlds\|area\|Area=[^}]+\}\})(\n\|-\n\|colspan='3'\|Portal Requirement must be met on the previous map with \d+ characters to enter this map)", worlds)
assert len(rows) == 4 or "Worlds" not in (WANTED or ["Worlds"]), rows
patch("Worlds", [(call + row, call) for call, row in rows])

patch("BallJoePickle", [
("{{ItemWrittenSourceStore|Item=BallJoePickle|Source=Arcade|Link=Arcade|Category=Arcade}}\n", ""),
])
print(json.dumps(out))
