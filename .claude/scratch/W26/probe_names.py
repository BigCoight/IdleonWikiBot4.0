"""Read-only: the table name (spec.name, or a board's id) and caption each
untitled sample table passes to Module:GameTable, through scribunto-console."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
sys.path.insert(0, str(Path(__file__).parent))
from build_sheet import EXTRA, OVERRIDES, lua_args  # noqa: E402

HERE = Path(__file__).parent
PROBE = r"""
local p = {}
function p.card(frame)
    local name, fn = frame.args.gt_module, frame.args.gt_fn
    local T = require('Module:GameTable')
    local seen = {}
    T.draw = function(f, spec) seen[#seen + 1] = 'D|' .. tostring(spec.name) .. '|' .. tostring(spec.caption or '') .. '|' .. f:getTitle() return '' end
    T.cards = function(f, spec) seen[#seen + 1] = 'C|' .. tostring(spec.id) .. '|' .. tostring(spec.caption or '') .. '|' .. f:getTitle() return '' end
    package.loaded['Module:GameTable'] = T
    local subject = require('Module:' .. name)
    local args = {}
    for k, v in pairs(frame.args) do if k ~= 'gt_module' and k ~= 'gt_fn' then args[k] = v end end
    pcall(subject[fn], frame:newChild { title = 'Module:' .. name, args = args })
    return table.concat(seen, '\n')
end
return p
"""
missing = json.load(open(HERE / "untitled.json", encoding="utf-8"))
inv = json.load(open(HERE / "invokes.json", encoding="utf-8"))
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
out = {}
for title, form in missing:
    module, fn = title.split(" · ")
    pair = f"{module}|{fn}"
    args = EXTRA[pair][1] if pair in EXTRA else OVERRIDES.get(pair, inv[pair][0][1])
    q = f"=p.card(mw.getCurrentFrame():newChild{{title = 'Card Review', args = {{{lua_args(module, fn, args)}}}}})"
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable/review", "content": PROBE,
                   "question": q, "token": token, "clear": "1"}, post=True)
    out[title] = str(got.get("return", "")).split("\n") if got.get("type") == "normal" else ["ERR " + str(got.get("message"))]
    print(title, out[title][:2], flush=True)
json.dump(out, open(HERE / "untitled_names.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
