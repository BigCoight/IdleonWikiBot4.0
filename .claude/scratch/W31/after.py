import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API); w.log_in(*upload.credentials(None, None))
pages = ["Dancing Coral","Coral Kid","Jelly","Dungeons","The Caverns/Shallow Caverns","Arcade/Gold Ball Shop Rotations",
 "Alchemy/Power Cauldron/Chart","Alchemy/Quicc Cauldron/Chart","Alchemy/High-IQ Cauldron/Chart","Alchemy/Kazam Cauldron/Chart",
 "Skill Mastery","Scripticus"]
for t in pages:
    w._call({"action":"purge","titles":t,"forcelinkupdate":"1"}, post=True)
    h = w._call({"action":"parse","format":"json","page":t,"prop":"text"})["parse"]["text"]["*"]
    errs = re.findall(r'class="[^"]*(?:\berror\b|scribunto-error)[^"]*"[^>]*>(.{0,100})', h)
    vis = re.sub(r"<style\b.*?</style>", "", h, flags=re.S)
    leaks = re.findall(r".{0,30}(?:\{\{|\|\*\}\}|BAD NUMBER|1 in INF).{0,30}", re.sub(r"<[^>]+>","",vis))
    print(f"{t}: notices={h.count('>DATA</span>')} errors={len(errs)} leaks={len(leaks)} wide={h.count('gt-wide')} across3={h.count('gt-across-3')} chips100k={h.count('Lv 100,000')}")
    for e in errs[:2]: print("   ERR", e)
    for l in leaks[:2]: print("   LEAK", l)
