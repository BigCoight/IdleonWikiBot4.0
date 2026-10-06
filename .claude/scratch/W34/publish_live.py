"""Publish the declared tables' first three subjects: Module:GameTable and
Module:TableNotes from their drafts, then each article's calls moved to
{{#invoke:GameTable|table|<Subject>|<table>}}. Dry run without --go.

Each page is built on its live text and refused if its revision moved or its
last editor is not the bot's account; each article is rendered before and after
and the two compared as HTML.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
ACCOUNT = "BigCoight"
MODULES = {"Module:GameTable": (102965, "wiki/Module_GameTable.lua",
                                "Tables a subject declares on its data page, drawn by one function: p.table"),
           "Module:TableNotes": (101419, "wiki/Module_TableNotes.lua",
                                 "The notice names the notes pages of the declared tables a page draws")}
SUBJECTS = {"Divinity": "Divinity", "Research": "Research", "ZenithMarket": "Zenith Market"}
w = Wiki(DEFAULT_API)
go = "--go" in sys.argv


def html(title: str) -> str:
    text = w._call({"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"}, post=True)
    return re.sub(r"<!--.*?-->", "", text["parse"]["text"]["*"], flags=re.S).strip()


def guarded(title: str, base: int | None, text: str, summary: str) -> int:
    now = w.revisions([title])[title]
    if base is not None and now.revid != base:
        raise SystemExit(f"STOPPED: {title} moved to {now.revid}")
    if now.user != ACCOUNT:
        raise SystemExit(f"STOPPED: {title} last saved by {now.user}")
    if not go:
        print(f"  would save {title} ({len(now.text)} -> {len(text)} bytes): {summary}")
        return now.revid
    w.edit(title, text, summary)
    after = w.revisions([title])[title]
    assert after.text.strip() == text.strip(), f"{title}: saved text differs"
    print(f"  saved {title} rev {after.revid}")
    return after.revid


calls = json.load(open(HERE / "live.json", encoding="utf-8"))["invokes"]
plans = {}
for subject, article in SUBJECTS.items():
    live = w.revisions([article])[article]
    text = live.text
    for key, found in calls.items():
        module, function = key.split("|", 1)
        if module != subject:
            continue
        for page, args in found:
            if page != article:
                continue
            old = "{{#invoke:" + module + "|" + function + args + "}}"
            assert text.count(old) == 1, (article, old, text.count(old))
            text = text.replace(old, "{{#invoke:GameTable|table|" + module + "|" + function + args + "}}")
    plans[article] = (live.revid, text)
    print(f"{article} rev {live.revid}: {live.text.count('{{#invoke:' + subject + '|')} calls moved")

before = {article: html(article) for article in plans}
if go:
    w.log_in(*upload.credentials(None, None))
for title, (base, local, summary) in MODULES.items():
    guarded(title, base, Path(local).read_text(encoding="utf-8"), summary)
for article, (base, text) in plans.items():
    subject = next(one for one, page in SUBJECTS.items() if page == article)
    guarded(article, base, text, f"{article}'s tables drawn by Module:GameTable from Module:{subject}/data.json")
if not go:
    raise SystemExit("dry run; nothing written")
print("purged", w.purge(list(plans)))
for article in plans:
    after = html(article)
    errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', after))
    print(f"  {article}: {'same HTML' if after == before[article] else 'HTML DIFFERS'}; errors {errors}")
