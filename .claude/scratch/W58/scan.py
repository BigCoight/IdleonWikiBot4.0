import sys, re, pathlib
sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
prefix = "" if "--articles" in sys.argv else "User:BigCoight/sandbox/"
out = pathlib.Path(".claude/scratch/W58")
for t in ["Pet Mart", "Pet Mart/History", "Tournament", "Tournament/Raids"]:
    r = w._call({"action": "parse", "page": prefix + t, "prop": "text|links", "format": "json", "disablelimitreport": "1"})["parse"]
    h = r["text"]["*"]
    (out / (t.replace("/", "_") + ".html")).write_text(h, encoding="utf-8")
    pat = {"error": r'class="error"', "scribunto": "scribunto-error", "{{": r"\{\{", "}}": r"\}\}", "pre": "<pre", "BAD": "BAD NUMBER", "INF": "1 in INF"}
    print(t, len(h), {k: len(re.findall(v, h)) for k, v in pat.items()}, "redlinks:", [l["*"] for l in r["links"] if "exists" not in l])
