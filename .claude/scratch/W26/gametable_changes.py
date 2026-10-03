"""W26's changes to Module:GameTable, as replacements that each must occur
exactly once in the live text.

    apply(text) -> the changed text

Run alone, it reads the live module and writes the sandbox draft beside this
file (Module_GameTable_sandbox.lua: the changes, drawing the sandbox
stylesheet) and the live text it was built on (live_Module_GameTable.lua).
"""

import sys
from pathlib import Path

HERE = Path(__file__).parent
STYLES = "src = 'Template:GameTable/styles.css'"
SANDBOX_STYLES = "src = 'User:BigCoight/sandbox/Card Review/styles.css'"

CHANGES = [
    # Which fields are big: a cost or a material, drawn at the card's foot.
    (
        """local function headText(head)
    head = mw.text.trim(tostring(head or ''))
    local rest = head:match('^[^|{%[]*=[^|{%[]*|(.*)$')
    return mw.text.trim(rest or head)
end
""",
        """local function headText(head)
    head = mw.text.trim(tostring(head or ''))
    local rest = head:match('^[^|{%[]*=[^|{%[]*|(.*)$')
    return mw.text.trim(rest or head)
end

-- Words in a field's head that mark it as a cost or a material.
local COSTLY = { 'cost', 'price', 'currency', 'item', 'liquid', 'material', 'ingredient', 'recipe', 'requirement' }

-- Whether an upgrade card's field is big (a cost, a material, a list),
-- drawn at the card's foot, or small (a number, a level, a word), drawn as
-- a chip under the name. A column's `chip = 'big'` or `'small'` decides
-- where the rule reads it wrongly.
local function bigField(column, cell)
    if column.chip == 'big' then return true end
    if column.chip == 'small' then return false end
    local head = mw.ustring.lower(plain(headText(column.head)))
    for _, word in ipairs(COSTLY) do
        if head:find(word, 1, true) then return true end
    end
    local s = tostring(cell or '')
    -- A list of lines, or a named thing: an item, or a picture with a name.
    if s:find('<br', 1, true) or s:find('\\n', 1, true) then return true end
    if s:find('{{ItemDisplay', 1, true) or s:find('{{Icons|[^}]*text=') then return true end
    local letters = plain(s):gsub('[^%a]', ''):gsub('^[KMBTQEx]+$', '')
    return s:find('[[File:', 1, true) ~= nil and #letters >= 3
end
""",
    ),
    (
        """            local image, body, chips, more = '', '', {}, {}""",
        """            local image, body, chips, more, costs = '', '', {}, {}, {}""",
    ),
    (
        """                elseif filled[column.id] then
                    chips[#chips + 1] = '<span class="gt-chip"><span class="gt-label">' .. headText(column.head) ..
                        '</span><span class="gt-value">' .. cell .. '</span></span>'
                end""",
        """                elseif filled[column.id] and bigField(column, cell) then
                    costs[#costs + 1] = '<div class="gt-cost"><span class="gt-label">' .. headText(column.head) ..
                        '</span><span class="gt-value">' .. cell .. '</span></div>'
                elseif filled[column.id] then
                    chips[#chips + 1] = '<span class="gt-chip"><span class="gt-label">' .. headText(column.head) ..
                        '</span><span class="gt-value">' .. cell .. '</span></span>'
                end""",
    ),
    (
        """                '<div class="gt-chips">' .. table.concat(chips, '') .. '</div>' .. text .. '</div>'""",
        """                '<div class="gt-chips">' .. table.concat(chips, '') .. '</div>' .. text ..
                (#costs > 0 and ('<div class="gt-costs">' .. table.concat(costs, '') .. '</div>') or '') .. '</div>'""",
    ),
    (
        """---                       where measuring its text before expansion misreads it""",
        """---                       where measuring its text before expansion misreads it;
---                       `chip` ('big' or 'small') places an upgrade card's field
---                       at the card's foot or under its name where the rule
---                       (a cost, a material or a list is big) misreads it""",
    ),
]


def apply(text: str) -> str:
    for old, new in CHANGES:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"Module:GameTable: expected one occurrence, found {count}:\n{old[:200]}")
        text = text.replace(old, new, 1)
    return text


if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[2]))
    from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

    live = Wiki(DEFAULT_API).read("Module:GameTable")
    (HERE / "live_Module_GameTable.lua").write_text(live, encoding="utf-8", newline="\n")
    draft = apply(live)
    assert draft.count(STYLES) == 2
    (HERE / "Module_GameTable_sandbox.lua").write_text(draft.replace(STYLES, SANDBOX_STYLES), encoding="utf-8",
                                                       newline="\n")
    print("Module:GameTable draft written")
