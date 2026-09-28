"""Read the wiki's Changelog/<version> pages and Changelog/<year> pages (read only).

Prints each version page's first lines, and every Changelog/<year> line that
names an event, to date the archived builds and the event editions.
"""
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
w = Wiki(DEFAULT_API)
titles = [f"Changelog/1.{n:02d}" for n in range(0, 23)] + [f"Changelog/{y}" for y in range(2020, 2027)]
got = w.read_many(titles)
EVENTS = re.compile(r"giftmas|anniversary|summer break|valen|easter|falloween|spring splendor|goldrush|cropfall|crossover|ios|event is live|event", re.I)
for t in titles:
    text = got.get(t)
    if text is None:
        print(f"== {t}: missing")
        continue
    (OUT / (t.replace("/", "__") + ".wiki")).write_text(text, encoding="utf-8")
    print(f"== {t}: {len(text)} bytes")
    if re.fullmatch(r"Changelog/\d{4}", t):
        for line in text.splitlines():
            if EVENTS.search(line) and len(line) < 600:
                print("   ", line[:400])
    else:
        print("   ", " / ".join(text.splitlines()[:6])[:400])
