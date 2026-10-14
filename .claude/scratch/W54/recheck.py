"""Read-only: every article using a changed module, rendered: errors, leaked calls, <pre>, and the new lines shown."""
import concurrent.futures, html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
MODULES = ["Module:Talent", "Module:Worlds", "Module:Skilling", "Module:Killroy", "Module:Laboratory", "Module:Caverns",
           "Module:PostOffice", "Module:NPC", "Module:Dungeons", "Module:Worship", "Module:CardPack", "Module:Equinox",
           "Module:Tesseract", "Module:Minehead", "Module:AtomCollider", "Module:Bubba", "Module:EventShop",
           "Module:TheRift", "Module:Tasks", "Template:TomeTable/row"]
WANT = {"Elemental Sorcerer": ["Casts"], "Special Talents": ["Dream Cloud #9", "Stamp Tramp"], "Catching": ["Litter Nest"],
        "Killroy's Slaughterhouse": ["times a week"], "Laboratory": ["bubbles a day"], "Woodsman": ["Shown", "class level 11"],
        "Nebulyte": ["Infinilyte", "150"], "Worship": ["Goblin Gorefest", "Breezy Battle"], "Worlds": ["Goblin Gorefest", "Litter Nest"]}
wiki = Wiki(DEFAULT_API)
articles = sorted({a for m in MODULES for a in wiki.embedded_in(m) if ":" not in a})


def check(article):
    h = Wiki(DEFAULT_API)._call({"action": "parse", "format": "json", "page": article, "prop": "text",
                                 "disablelimitreport": "1"})["parse"]["text"]["*"]
    body = re.sub(r"<style.*?</style>", "", h, flags=re.S)
    plain = html.unescape(re.sub(r"<[^>]+>", " ", body))
    return article, (len(re.findall(r'class="(?:error|scribunto-error)', h)), len(re.findall(r"{{(?! )", plain)) + plain.count("|*}}"),
                     body.count("<pre"), body.count("File:.png"), {w: plain.count(w) for w in WANT.get(article, [])})


bad = []
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    for article, (errors, leaks, pres, empty, want) in pool.map(check, articles):
        if errors or leaks or pres or empty or (want and not all(want.values())):
            bad.append((article, errors, leaks, pres, empty, want))
        elif want:
            print("shown", article, want)
print(f"{len(articles)} articles; {len(bad)} with a problem or a missing line")
for one in bad[:30]:
    print("  ", one)
