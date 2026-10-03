"""For every bot-table call on the articles, the form the sandbox rule picks:
runs the sandbox module with a probe appended in scribunto-console (saves
nothing) and writes one line per table drawn."""

import json
import re
import sys
from pathlib import Path

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

HERE = Path(__file__).parent
PROBE = r"""
function p.probe(frame)
    local args = frame.args
    local found = {}
    local shim = setmetatable({
        draw = function(f, spec)
            local cellsOf = reader(spec)
            local role = roles(spec, cellsOf)
            local cols = {}
            for _, column in ipairs(spec.columns) do cols[#cols + 1] = (column.head or '') .. '=' .. role[column.id] end
            local n = 0
            for _, row in ipairs(spec.rows) do if not row.raw then n = n + 1 end end
            found[#found + 1] = { form = formOf(spec, nil), caption = spec.caption or '', name = spec.name or '',
                rows = n, perRow = spec.perRow or 1, cols = cols }
            return ''
        end,
        cards = function(f, spec) found[#found + 1] = { form = 'board', name = spec.id, rows = #spec.cards, cols = {} } return '' end,
    }, { __index = T })
    package.loaded['Module:GameTable'] = shim
    package.loaded['Module:' .. args.module] = nil
    local subject = require('Module:' .. args.module)
    local pass = {}
    for k, v in pairs(args) do if k ~= 'module' and k ~= 'fn' then pass[k] = v end end
    local ok, err = pcall(subject[args.fn], frame:newChild({ title = 'Module:' .. args.module, args = pass }))
    package.loaded['Module:GameTable'] = T
    if not ok then return mw.text.jsonEncode({ error = tostring(err) }) end
    return mw.text.jsonEncode(found)
end
"""


def lua(text):
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"


def split(args):
    out, depth, cur = [], 0, ''
    for i, ch in enumerate(args):
        two = args[i:i + 2]
        if two in ('[[', '{{'):
            depth += 1
        if two in (']]', '}}'):
            depth -= 1
        if ch == '|' and depth == 0:
            out.append(cur)
            cur = ''
        else:
            cur += ch
    out.append(cur)
    return [a for a in out if a.strip()]


calls = json.load(open(sys.argv[1]))
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
live = w.read("Module:GameTable/sandbox")
content = live.replace("\nreturn p", PROBE + "\nreturn p")
seen, results = set(), []
for call in calls:
    key = (call["module"], call["fn"], call["args"])
    if key in seen:
        continue
    seen.add(key)
    args = {"module": call["module"], "fn": call["fn"]}
    positional = 0
    for part in split(call["args"]):
        k, sep, v = part.partition("=")
        if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
            args[k.strip()] = v.strip()
        else:
            positional += 1
            args[str(positional)] = part.strip()
    q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable/sandbox", "content": content,
                   "question": f"=p.probe(mw.getCurrentFrame():newChild{{title = 'Probe', args = {{{q}}}}})",
                   "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        results.append({"page": call["page"], "call": key, "error": got.get("message")})
        continue
    found = json.loads(got["return"])
    results.append({"page": call["page"], "call": key, "found": found})
json.dump(results, open(sys.argv[2], "w"), indent=1)
print(len(results))
