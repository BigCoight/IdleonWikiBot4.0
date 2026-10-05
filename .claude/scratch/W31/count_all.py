import json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
w = Wiki(DEFAULT_API)
before = json.load(open(r"C:\Users\AJZul\AppData\Local\Temp\notices.json"))
titles = list(before)
def one(t):
    try:
        h = w._call({"action":"parse","format":"json","page":t,"prop":"text"})["parse"]["text"]["*"]
        return t, h.count('>DATA</span>')
    except Exception as e:
        return t, -1
with ThreadPoolExecutor(6) as ex: res = dict(ex.map(one, titles))
bad = {t:(before[t],c) for t,c in res.items() if c != 1}
print(len(res), "pages;", "not exactly one:", len(bad)); print(bad)
