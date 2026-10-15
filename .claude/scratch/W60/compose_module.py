"""Compose Module:PackMule from the generated layout: six materials to a row and the material card's own layout.

    python .claude/scratch/W60/compose_module.py <generated.lua> <final.lua> <sandbox.lua>
"""
import sys

src, final, sandbox = sys.argv[1:4]
s = open(src, encoding="utf8", newline="").read().replace("\r\n", "\n")
old = "layout.materials = {\n    caption = '{list}',\n    form = 'upgrade',\n"
assert s.count(old) == 1
s = s.replace(old, old + "    across = 6,\n")
card = """-- A material's card: the item on the left, how many on the right, never wrapped.
layout.materials.card = function(row, cells, level)
    return '<div style="display:flex;align-items:center;justify-content:space-between;gap:8px">' .. cells.item ..
        '<span style="white-space:nowrap;flex-shrink:0">' .. cells.quantity .. '</span></div>'
end

"""
ret = "return T.subject('PackMule', layout)"
assert s.count(ret) == 1
s = s.replace(ret, card + ret)
open(final, "w", encoding="utf8", newline="").write(s)
open(sandbox, "w", encoding="utf8", newline="").write(s.replace(ret, ret.replace("'PackMule'", "'PackMule/sandbox'")))
print("composed")
