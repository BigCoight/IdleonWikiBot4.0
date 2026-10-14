"""The review pages: each article's calls of a changed module, pointed at its /sandbox, under the bot's sandbox.

    python .claude/scratch/W54/review_pages.py [--go]
"""
import argparse, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

ROOT_PAGE = "User:BigCoight/sandbox/Notes Sweep"
ARTICLES = {
    "Talent": ["Beginner", "Journeyman", "Maestro", "Elemental Sorcerer", "Special Talents"],
    "Worlds": ["Worlds"], "Skilling": ["Catching", "Mining"], "Killroy": ["Killroy's Slaughterhouse"],
    "Laboratory": ["Laboratory"], "PostOffice": ["Post Office/calculator"],
}
SEARCH = {"Caverns": ["bellActions", "harpStrings"]}
NPCS = ["Woodsman", "Nebulyte", "Obol Altar", "Postboy Pablob"]
SUMMARY = "Sandbox: review page calling the draft module"

parser = argparse.ArgumentParser()
parser.add_argument("--go", action="store_true")
args = parser.parse_args()
wiki = Wiki(DEFAULT_API)
for module, functions in SEARCH.items():
    for function in functions:
        got = wiki._call({"action": "query", "list": "search", "srsearch": f'insource:"{module}|{function}"',
                          "srnamespace": "0", "format": "json"})
        ARTICLES.setdefault(module, []).extend(one["title"] for one in got["query"]["search"])
pages = {}
for module, articles in ARTICLES.items():
    for article in dict.fromkeys(articles):
        text = wiki.read(article) or ""
        calls = re.findall(r"\{\{#invoke:%s\|(?:[^{}]|\{\{[^{}]*\}\})*\}\}" % re.escape(module), text)
        # Module:Talent is called through Template:TalentTable on a class page.
        calls += [one.replace("{{TalentTable|", "{{#invoke:Talent|tab|", 1)
                  for one in re.findall(r"\{\{TalentTable\|[^{}]*\}\}", text)] if module == "Talent" else []
        if not calls:
            print(f"no call of {module} on {article}")
            continue
        body = "\n\n".join(one.replace(f"{{{{#invoke:{module}|", f"{{{{#invoke:{module}/sandbox|", 1) for one in calls)
        pages[f"{ROOT_PAGE}/{article}"] = f"Draft of [[{article}]]: its calls of Module:{module}, drawn by Module:{module}/sandbox.\n\n{body}\n"
pages[f"{ROOT_PAGE}/NPCs"] = "Draft of the NPC box's Shown line, drawn by Module:NPC/sandbox.\n\n" + "\n".join(
    f"{{{{NPCInfobox/Box/sandbox|Name={one}}}}}" for one in NPCS) + "\n"
for title, text in pages.items():
    print(f"{title}: {len(text)} bytes, {text.count('#invoke')} calls")
if args.go:
    wiki.log_in(*upload.credentials(None, None))
    for title, text in pages.items():
        wiki.edit(title, text, SUMMARY)
        print(f"saved {title}")
