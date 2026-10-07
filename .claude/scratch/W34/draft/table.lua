
-- DRAFT for the survey stop: the generic entry point. Appended to the live
-- Module:GameTable before its `return p` and rendered through TemplateSandbox;
-- nothing is saved. DEMO holds the draft data page, since TemplateSandbox
-- replaces one page at a time.

local DEMO = { Divinity = mw.text.jsonDecode([====[@@DIVINITY@@]====]) }

-- The column kinds: each draws one cell from the row's value. A new kind is a
-- function here and a class in the bot's Python, under the same name.
local KINDS = {}
function KINDS.amount(value) return p.amount(value) end
function KINDS.exact(value)
    if value == nil then return '&mdash;' end
    return string.format('%d', value)
end
function KINDS.chance(value) return p.chance(value) end
function KINDS.text(value) return p.text(value) end
function KINDS.picture(value, column)
    if not value or value == '' then return '' end
    return '[[File:' .. value .. (column.size and ('|' .. string.format('%d', column.size) .. 'px') or '') .. '|link=]]'
end

local function drawCell(column, value, row)
    local kind = KINDS[column.kind]
    if not kind then return '<span class="error">no column kind ' .. mw.text.nowiki(tostring(column.kind)) .. '</span>' end
    return kind(value, column, row)
end

--- {{#invoke:GameTable|table|<Subject>|<table>}}: any table a subject declares
--- in its data page's _tables block. Options: caption=, style= (cards or
--- table), collapsed=yes, columns= (ids, comma-separated, in the order drawn),
--- and <field>=<value> to keep only the rows whose field holds that value.
function p.table(frame)
    local subject, name = mw.text.trim(frame.args[1] or ''), mw.text.trim(frame.args[2] or '')
    local data = DEMO[subject] or mw.loadJsonData('Module:' .. subject .. '/data.json')
    local declared = data._tables and data._tables[name]
    if not declared then
        return '<strong class="error">Module:GameTable: ' .. mw.text.nowiki(subject) .. ' declares no table ' ..
            mw.text.nowiki(name) .. '</strong>'
    end
    local reserved = { caption = true, style = true, collapsed = true, columns = true, level = true }
    local wanted
    if frame.args.columns and frame.args.columns ~= '' then
        wanted = {}
        for id in mw.text.gsplit(frame.args.columns, ',', true) do wanted[mw.text.trim(id)] = true end
    end
    local columns, makers = {}, {}
    for _, column in ipairs(declared.columns) do
        if column.kind == 'spread' then
            for at, head in ipairs(column.heads) do
                local id = column.id .. at
                if not wanted or wanted[column.id] or wanted[id] then
                    columns[#columns + 1] = { id = id, head = head }
                    makers[#makers + 1] = { id = id, draw = function(row)
                        local list = row[column.field]
                        return drawCell(column.each, list and list[at], row)
                    end }
                end
            end
        elseif not wanted or wanted[column.id] then
            columns[#columns + 1] = { id = column.id, head = column.head, role = column.role, chip = column.chip,
                align = column.align }
            makers[#makers + 1] = { id = column.id, draw = function(row)
                return drawCell(column, row[column.field or column.id], row)
            end }
        end
    end
    local rows = {}
    for _, row in ipairs(data[name]) do
        local keep = true
        for arg, value in pairs(frame.args) do
            if type(arg) == 'string' and not reserved[arg] and tostring(row[arg]) ~= value then keep = false end
        end
        if keep then
            local cells = {}
            for _, maker in ipairs(makers) do cells[maker.id] = maker.draw(row) end
            rows[#rows + 1] = { key = row[declared.key], cells = cells }
        end
    end
    local class = 'wikitable' .. ((declared.collapsible or frame.args.collapsed == 'yes') and ' mw-collapsible' or '') ..
        (frame.args.collapsed == 'yes' and ' mw-collapsed' or '')
    return p.draw(frame, { name = name, caption = (frame.args.caption ~= '' and frame.args.caption) or declared.caption,
        class = class, form = declared.form, rows = rows, columns = columns,
        notes = declared.notes and p.notes(declared.notes) or nil })
end
