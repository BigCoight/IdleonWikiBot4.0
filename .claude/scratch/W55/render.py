"""Render every page that reads Module:Bonuses, before and after the publish (action=parse, nothing saved).

- before: the live page.
- data: the page as the calls draft leaves it, with the draft data.json sandboxed in.
- notes: the live page with the Skilling Bonus notes draft sandboxed in (live data).

Each render is scanned for errors and leaks; rows are counted as table rows plus cards.
"""
import html
import json
import pathlib
import re
import sys

from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = pathlib.Path(__file__).parent
D = HERE / "drafts"
w = Wiki(DEFAULT_API)
DATA = (D / "data_Module_Bonuses_data_json.json").read_text(encoding="utf-8")
NOTES = (D / "notes_Data_Skilling_Bonus_Notes.txt").read_text(encoding="utf-8")


def safe(title: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", title)


def scan(text: str) -> dict:
    plain = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.S)
    return {"errors": len(re.findall(r'class="(?:[^"]* )?error|scribunto-error', plain)),
            "bad": plain.count("BAD NUMBER") + plain.count("1 in INF"),
            "leaks": len(re.findall(r"\{\{|\}\}|\|\*\}\}", html.unescape(plain))),
            "pre": plain.count("<pre"),
            "rows": plain.count("<tr") + plain.count('class="gt-card'),
            "noted": plain.count("Not yet read from the game")}


def parse(title: str, text: str | None, sandbox: tuple[str, str, str] | None) -> dict:
    params = {"action": "parse", "prop": "text", "disablelimitreport": "1"}
    if text is None:
        params["page"] = title
    else:
        params.update({"title": title, "text": text, "contentmodel": "wikitext"})
    if sandbox:
        params.update({"templatesandboxtitle": sandbox[0], "templatesandboxtext": sandbox[1],
                       "templatesandboxcontentmodel": sandbox[2]})
    return scan(w._call(params, post=True)["parse"]["text"]["*"])


titles = [p["title"] for p in w._call({"action": "query", "list": "embeddedin", "eititle": "Module:Bonuses",
                                       "eilimit": "500"})["query"]["embeddedin"]]
titles += [p["title"] for p in w._call({"action": "query", "list": "allpages", "apprefix": "Skillingbonus/",
                                        "apnamespace": "10", "aplimit": "500"})["query"]["allpages"]]
titles = sorted(set(titles))
report = {}
for at, title in enumerate(titles):
    draft = D / f"calls_{safe(title)}.txt"
    text = draft.read_text(encoding="utf-8") if draft.exists() else None
    report[title] = {"before": parse(title, None, None),
                     "data": parse(title, text, ("Module:Bonuses/data.json", DATA, "json")),
                     "notes": parse(title, None, ("Data:Skilling Bonus Notes", NOTES, "wikitext"))}
    print(at + 1, len(titles), title, report[title], flush=True)
(HERE / "render.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
worse = {t: r for t, r in report.items()
         if any(r[k][f] > r["before"][f] for k in ("data", "notes") for f in ("errors", "bad", "leaks", "pre"))}
print("pages", len(report), "with a new problem:", len(worse))
for t, r in worse.items():
    print("  ", t, r)
sys.exit(1 if worse else 0)
