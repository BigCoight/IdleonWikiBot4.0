"""Which live tables drawn as upgrade cards have a column whose cells are all
empty but whose notes fill them: such a column is dropped from the cards by
Module:GameTable 99684-99692. Runs the live module with a probe appended in
scribunto-console (saves nothing)."""

import json
import re
import sys

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

PROBE = r"""
function p.notesProbe(frame)
    local args, found = frame.args, {}
    local shim = setmetatable({ draw = function(f, spec)
        local role, title, filled = roles(spec)
        local form = formOf(f, spec, role)
        local lost = {}
        for _, column in ipairs(spec.columns) do
            if not filled[column.id] then
                for _, row in ipairs(spec.rows) do
                    if not row.raw then
                        local cells = noted(spec, row)
                        if not blank(cells[column.id]) then lost[#lost + 1] = headText(column.head) .. ' (' .. column.id .. ')' break end
                    end
                end
            end
        end
        found[#found + 1] = { form = form, name = spec.name or '', caption = spec.caption or '', lost = lost }
        return ''
    end }, { __index = p })
    package.loaded['Module:GameTable'] = shim
    package.loaded['Module:' .. args.module] = nil
    local subject = require('Module:' .. args.module)
    local pass = {}
    for k, v in pairs(args) do if k ~= 'module' and k ~= 'fn' then pass[k] = v end end
    local ok, err = pcall(subject[args.fn], frame:newChild({ title = 'Module:' .. args.module, args = pass }))
    package.loaded['Module:GameTable'] = p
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
    out, depth, cur = [], 0, ""
    for i, ch in enumerate(args):
        two = args[i:i + 2]
        if two in ("[[", "{{"):
            depth += 1
        if two in ("]]", "}}"):
            depth -= 1
        if ch == "|" and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [a for a in out if a.strip()]


calls = json.load(open(sys.argv[1]))
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
source = open(sys.argv[2], encoding="utf-8").read() if len(sys.argv) > 2 else w.read("Module:GameTable")
content = source.replace("\nreturn p", PROBE + "\nreturn p")
seen, hits, errors = set(), [], []
for call in calls:
    key = (call["module"], call["fn"], call["args"])
    if key in seen:
        continue
    seen.add(key)
    args, n = {"module": call["module"], "fn": call["fn"]}, 0
    for part in split(call["args"]):
        k, sep, v = part.partition("=")
        if sep and re.fullmatch(r"\s*[\w ]+\s*", k):
            args[k.strip()] = v.strip()
        else:
            n += 1
            args[str(n)] = part.strip()
    q = ", ".join(f"[ {lua(k)} ] = {lua(v)}" for k, v in args.items())
    got = w._call({"action": "scribunto-console", "title": "Module:GameTable", "content": content,
                   "question": f"=p.notesProbe(mw.getCurrentFrame():newChild{{title = {lua(call['page'])}, args = {{{q}}}}})",
                   "token": token, "clear": "1"}, post=True)
    if got.get("type") != "normal":
        errors.append((key, got.get("message")))
        continue
    found = json.loads(got["return"])
    if isinstance(found, dict):
        errors.append((key, found))
        continue
    for t in found:
        if t["lost"]:
            hits.append((call["page"], call["module"], call["fn"], t["form"], t["name"], t["caption"], t["lost"]))
print("calls", len(seen), "errors", len(errors))
for e in errors[:5]:
    print(" error", e)
for h in hits:
    print(" ", h)
