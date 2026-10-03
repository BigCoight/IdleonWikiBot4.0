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

TITLES = "'Module:GameTable/titles.json'"
SANDBOX_TITLES = "'Module:GameTable/sandbox/titles.json'"

CHANGES = [
    # Every table has a title (W26 decision 9): one a table is drawn without
    # comes from Module:GameTable/titles.json, keyed by module and table name.
    (
        r"""local Notes = require('Module:Notes')
""",
        r"""local Notes = require('Module:Notes')

-- Default titles: "<module>|<table name>" (a board's id) to the title a table
-- drawn without a caption takes; a `*` in a key matches any run of text
-- ("Arcade|bucket*"). An article's |caption= stands over it.
local TITLES = 'Module:GameTable/titles.json'

local function defaultTitle(frame, name)
    local ok, titles = pcall(mw.loadJsonData, TITLES)
    if not ok or not titles or not frame then return nil end
    local key = (frame:getTitle() or ''):gsub('^Module:', '') .. '|' .. tostring(name or '')
    if titles[key] then return titles[key] end
    for pattern, title in pairs(titles) do
        if pattern:find('*', 1, true) then
            local lua = '^' .. pattern:gsub('[%^%$%(%)%%%.%[%]%+%-%?]', '%%%0'):gsub('%*', '.*') .. '$'
            if key:match(lua) then return title end
        end
    end
    return nil
end
""",
    ),
    (
        r"""function p.draw(frame, spec)
    local role, title, filled = roles(spec)
""",
        r"""function p.draw(frame, spec)
    if not spec.caption or spec.caption == '' then spec.caption = defaultTitle(frame, spec.name) end
    local role, title, filled = roles(spec)
""",
    ),
    (
        r"""    return frame:preprocess(frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        '\n' .. table.concat(board, '\n') .. '\n' .. table.concat(key, '\n'))""",
        r"""    local caption = (spec.caption and spec.caption ~= '') and spec.caption or defaultTitle(frame, spec.id)
    return frame:preprocess(frame:extensionTag('templatestyles', '', { src = 'Template:GameTable/styles.css' }) ..
        (caption and ('\n<div class="gt-caption">' .. caption .. '</div>') or '') ..
        '\n' .. table.concat(board, '\n') .. '\n' .. table.concat(key, '\n'))""",
    ),
    (
        r"""---   id        the board's anchor, unique on the page; key lines are id-1, id-2..""",
        r"""---   id        the board's anchor, unique on the page; key lines are id-1, id-2..
---   caption   the board's title (else Module:GameTable/titles.json's, keyed by id)""",
    ),
    # A row that leads with a name reads as a card (W26 decision 8): name,
    # small fields, text, costs at the foot. A table of levels or steps (a
    # row opening with a number) stays a table, as does one whose raw rows
    # are data rather than group headings.
    (
        """-- The form: the article's `style=` over the subject's `form` over the rule.
-- The rule keeps a table where cards would not help: entries side by side,
-- columns without headings, one column, or three short columns or fewer; a
-- text column makes upgrade cards; names and numbers make number cards.
local function formOf(frame, spec, role)""",
        """-- Words that make a row's first cell a step, not a name (Level 3, Tier 2).
local STEPS = { 'level', 'lv', 'lvl', 'tier', 'wave', 'rank', 'stage', 'floor', 'day', 'week', 'round' }

-- The words a cell shows, a template read as the text it draws: its text=,
-- or its last argument ({{ItemDisplay|Copper Ore}}, {{Numdisplay|1}}).
local function shownText(cell)
    local s = tostring(cell or ''):gsub('{{([^{}]*)}}', function(inner)
        return inner:match('|%s*text%s*=%s*([^|]*)') or inner:match('|%s*([^|=]*)%s*$') or ''
    end)
    return plain(s)
end

-- Whether a table's rows lead with a name: the first headed column that is
-- not a picture names the row, and its cells are short words, never a
-- number, a quantity or a step.
local function leadsWithName(spec, role, title)
    local first
    for _, column in ipairs(spec.columns) do
        if column.head and role[column.id] ~= 'image' then first = column.id break end
    end
    if not first or first ~= title then return false end
    local seen = 0
    for _, row in ipairs(spec.rows) do
        if not row.raw then
            local s = shownText(row.cells[title])
            if s ~= '' then
                if not mw.ustring.find(s, '^%a') or mw.ustring.len(s) > 40 then return false end
                local word = mw.ustring.lower(mw.ustring.match(s, '^(%a+)') or '')
                for _, step in ipairs(STEPS) do
                    if word == step and mw.ustring.find(s, '^%a+%.?%s*%d') then return false end
                end
                seen = seen + 1
                if seen == 12 then break end
            end
        end
    end
    return seen > 0
end

-- Whether a raw row is data (cells of its own) rather than a group heading.
local function rawData(spec)
    for _, row in ipairs(spec.rows) do
        if row.raw and (row.raw:find('||', 1, true) or select(2, row.raw:gsub('\\n[|!]', '')) > 1) then
            return true
        end
    end
    return false
end

-- The form: the article's `style=` over the subject's `form` over the rule.
-- The rule keeps a table where cards would not help: entries side by side,
-- columns without headings, one column, rows that are levels or steps, or
-- two columns; a text column, or a row that leads with a name and has two
-- fields or more, makes upgrade cards; numbers otherwise make number cards.
local function formOf(frame, spec, role, title)""",
    ),
    (
        """    if unnamed > 1 or columns <= 1 then return 'table' end
    if long then return 'upgrade' end
    if columns <= 3 then return 'table' end
    return 'numbers'""",
        """    if unnamed > 1 or columns <= 1 then return 'table' end
    if long then return 'upgrade' end
    if columns >= 3 and title and leadsWithName(spec, role, title) and not rawData(spec) then return 'upgrade' end
    if columns <= 3 then return 'table' end
    return 'numbers'""",
    ),
    (
        """    local form = formOf(frame, spec, role)""",
        """    local form = formOf(frame, spec, role, title)""",
    ),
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
    assert draft.count(STYLES) == 2 and draft.count(TITLES) == 1
    sandbox = draft.replace(STYLES, SANDBOX_STYLES).replace(TITLES, SANDBOX_TITLES)
    (HERE / "Module_GameTable_sandbox.lua").write_text(sandbox, encoding="utf-8", newline="\n")
    print("Module:GameTable draft written")
