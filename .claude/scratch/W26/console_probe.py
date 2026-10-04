"""Probe with scribunto-console (saves nothing): can a review module hand a
subject module a patched Module:GameTable through package.loaded, and call the
subject's function with a child frame?"""
import sys

sys.path.insert(0, ".")
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

LUA = r"""
local p = {}
function p.probe(frame)
    local T = require('Module:GameTable')
    local seen = {}
    local draw = T.draw
    T.draw = function(f, spec)
        seen[#seen + 1] = (spec.name or '?') .. ':' .. #spec.rows
        local rows = {}
        for _, row in ipairs(spec.rows) do
            if not row.raw then rows[1] = row break end
        end
        spec.rows = rows
        return draw(f, spec)
    end
    package.loaded['Module:GameTable'] = T
    local subject = require('Module:Anvil')
    local child = frame:newChild{ title = 'Module:Anvil', args = { tab = '1' } }
    local out = subject.tab(child)
    return table.concat(seen, ',') .. ' / ' .. #out .. ' / ' .. tostring(package.loaded['Module:GameTable'] == T)
end
return p
"""

w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
got = w._call({"action": "scribunto-console", "title": "Module:GameTable/review", "content": LUA,
               "question": "=p.probe(mw.getCurrentFrame())", "token": token, "clear": "1"}, post=True)
print(got.get("type"), got.get("message"), got.get("return"), got.get("print"))
