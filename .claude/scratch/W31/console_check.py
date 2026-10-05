"""Loads each local module draft in Scribunto's console (saves nothing) and runs probes."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
tok = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
def run(title, file, question):
    content = (ROOT / "wiki" / file).read_text(encoding="utf-8")
    r = w._call({"action": "scribunto-console", "title": title, "content": content, "question": question, "token": tok}, post=True)
    print(title, "->", (r.get("return") or r.get("print") or r.get("error") or r)[:300] if isinstance(r.get("return", r.get("print", "")), str) else r)
for t, f in [("Module:GameTable","Module_GameTable.lua"),("Module:Caverns","Module_Caverns.lua"),("Module:Arcade","Module_Arcade.lua"),("Module:Alchemy","Module_Alchemy.lua"),("Module:TableNotes","Module_TableNotes.lua")]:
    run(t, f, "=type(p)")

print("---- probes")
def probe(title, file, q, show=1500):
    content = (ROOT / "wiki" / file).read_text(encoding="utf-8")
    r = w._call({"action": "scribunto-console", "title": title, "content": content, "question": q, "token": tok}, post=True)
    out = r.get("return") if r.get("return") else r.get("print") or r.get("error") or r
    print(title, "::", str(out)[:show]); print()
two = ("=(function() local root=mw.getCurrentFrame(); local function call(args) local tf=root:newChild{title='Template:TableNotes',args=args}; return p.notice(tf:newChild{title='Module:TableNotes',args={}}) end;"
       " local a=call({'Coral Reef'}); local b=call({note='NPCNote'}); local c=call({'Coral Reef'}); return 'A='..#a..' B=['..#b..'] C=['..#c..'] '..a:gsub('<[^>]+>','') end)()")
probe("Module:TableNotes","Module_TableNotes.lua",two)
chart = "=(function() local f=mw.getCurrentFrame():newChild{title='t',args={cauldron='Power Cauldron'}}; return p.chart(f) end)()"

