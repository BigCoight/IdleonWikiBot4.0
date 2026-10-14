"""After the publish: every Module:Bonuses reader parsed live and scanned, against the pre-publish render;
and the hand-row check on the live notes pages and data."""
import json
import pathlib
import re
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from notes_hand_rows import hand_row_flags  # noqa: E402

HERE = pathlib.Path(__file__).parent
w = Wiki(DEFAULT_API)
before = json.loads((HERE / "render.json").read_text(encoding="utf-8"))


def scan(text: str) -> dict:
    import html
    plain = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.S)
    return {"errors": len(re.findall(r'class="(?:[^"]* )?error|scribunto-error', plain)),
            "bad": plain.count("BAD NUMBER") + plain.count("1 in INF"),
            "leaks": len(re.findall(r"\{\{|\}\}|\|\*\}\}", html.unescape(plain))),
            "pre": plain.count("<pre"),
            "rows": plain.count("<tr") + plain.count('class="gt-card'),
            "noted": plain.count("Not yet read from the game")}


now = {}
for title in before:
    now[title] = scan(w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"},
                              post=True)["parse"]["text"]["*"])
worse = {t: (before[t]["before"], v) for t, v in now.items()
         if any(v[f] > before[t]["before"][f] for f in ("errors", "bad", "leaks", "pre"))}
total = {k: sum(v[k] for v in now.values()) for k in ("errors", "bad", "rows", "noted")}
print("pages", len(now), "new problems", len(worse), "| live now:", total,
      "| before:", {k: sum(v["before"][k] for v in before.values()) for k in ("rows", "noted")})
for t, pair in worse.items():
    print("  ", t, pair)
texts = w.read_many(["Data:Skilling Bonus Notes", "Data:3D Printer Notes", "Data:Coins Notes",
                     "Data:Crystal Monster Notes"])
flags = hand_row_flags(w, texts)
print("hand-row check:", len(flags), "failing")
for one in flags[:10]:
    print("  ", one["page"], one["template"], one["row"], one["why"])
