-- What raises a max level past its base, from a subject's data page.
--
--   {{#invoke:Max Level|table|subject=Divinity|name=blessing|caption=Blessing Max Level}}
--   {{#invoke:Max Level|sources|subject=Divinity|name=blessing}}   -> the same as a list
--   {{#invoke:Max Level|base|subject=Divinity|name=blessing}}   -> 100
--   {{#invoke:Max Level|most|subject=Divinity|name=blessing}}   -> the max with every source at its most, or "no cap"
--   {{#invoke:Max Level|applies|subject=CoralReef|name=coral}}   -> what the cap reaches, where only some: "Pillar Coral"
--   {{#invoke:Max Level|table|...|applies=Coral Type}}   -> the table names what the cap reaches in a column of that head
--   {{#invoke:Max Level|table|...|total=Total}}   -> the last row's name, for a sum that is no max level
--   MaxLevel.folded(subject, name, caption, total)   -> the table, closed, for another module's cell
--
-- The subject publishes `max_levels` values, one entry per max level (`name`): its base, its
-- most (empty where a source has no cap) and each source with its system, its page, the
-- game's text and what it adds: a flat amount, or an amount a level up to its most levels.
local T = require("Module:GameTable")

local p = {}

local function entry(frame)
    local args = frame.args
    local held = T.values(args.subject or "", "max_levels")[args.name or ""]
    assert(held, "Max Level: no max_levels entry '" .. tostring(args.name) .. "' on Module:"
        .. tostring(args.subject) .. "/data.json")
    return held
end

local function number(n)
    return "{{Numdisplay|" .. string.format("%.15g", n) .. "}}"
end

--- What one source adds, in the wiki's per-level notation; `short` leaves out how far it
--- goes (a table shows that in a column of its own).
local function own(one, short)
    if one.fixed then
        return "+" .. number(one.fixed)
    elseif one.perLevel and one.per then
        -- A source counted by something other than its own level (a trade, an atom's level).
        return "+" .. number(one.perLevel) .. " per " .. one.per
    elseif one.perLevel then
        local text = "+{" .. number(one.perLevel) .. " per level}"
        if one.mostLevels and not short then
            text = text .. ", up to +" .. number(one.most)
        end
        return text
    elseif one.approaches then
        return "approaching +" .. number(one.approaches)
    elseif one.grows then
        return "grows with " .. one.grows
    end
    return ""
end

--- What one source adds, and what it reaches with the doubler that multiplies it, where one does.
local function adds(one, short)
    local text = own(one, short)
    if one.doubledBy and one.most then
        text = text .. " (+" .. number(one.most) .. " with " .. one.doubledBy .. ")"
    end
    return text
end

--- The source's name, linked to its page, with the game's text as a tooltip,
--- its mark filled with what the source adds.
local function named(one)
    local name = one.page and ("[[" .. one.page .. "|" .. one.name .. "]]") or one.name
    if not one.text then
        return name
    end
    local filled = one.text:gsub("@", " "):gsub("%s+", " "):gsub("[{$]", function()
        return one.fixed and string.format("%.15g", one.fixed)
            or one.perLevel and ("{" .. string.format("%.15g", one.perLevel) .. " per level}")
            or one.approaches and string.format("%.15g", one.approaches) or ""
    end)
    return name .. "{{Tooltip|" .. mw.text.nowiki(filled) .. "|*}}"
end

local BOLD = "'''"

--- A list from the data page as a plain table: a loaded data page's tables
--- answer `#` with 0, so a list is counted by walking it.
local function list(held)
    local names = {}
    for _, name in ipairs(held or {}) do names[#names + 1] = name end
    return names
end

--- The names a rule reaches, where it reaches only some: "A", "A and B", "A, B and C".
local function reached(held)
    local names = list(held.appliesTo)
    if #names <= 1 then
        return names[1] or ""
    end
    local listed = {}
    for at = 1, #names - 1 do listed[#listed + 1] = names[at] end
    return table.concat(listed, ", ") .. " and " .. names[#names]
end

function p.sources(frame)
    local items = {}
    for _, one in ipairs(entry(frame).sources) do
        local system = (one.system and one.system ~= one.name) and (" (" .. one.system .. ")") or ""
        items[#items + 1] = "* " .. named(one) .. system .. ": " .. adds(one)
    end
    return frame:preprocess(table.concat(items, "\n"))
end

--- The sources as a table: each source, its system, what it adds and how far it goes; then
--- the base and the max level with every source at its most.
function p.table(frame)
    local held = entry(frame)
    -- A head for what the cap reaches puts it in a column of its own, named on every row.
    local head = frame.args.applies
    local column = head and head ~= "" and #list(held.appliesTo) > 0
    local applies = column and reached(held) or nil
    local rows = {}
    for at, one in ipairs(held.sources) do
        local picture = one.picture and ("[[File:" .. one.picture .. "|28px|link=]] ") or ""
        rows[#rows + 1] = { key = tostring(at), cells = {
            source = picture .. named(one), applies = applies, system = one.system or "", adds = adds(one, true),
            most = one.reached == false and "not obtainable yet"
                or one.most and ("+" .. number(one.most)) or "no cap" } }
    end
    -- A rule whose rows each hold their own base (a market's upgrades) shows what it adds to it.
    local base, most
    if held.base then
        base = number(held.base) .. " base"
        most = held.most and number(held.most) or "no cap"
    else
        base = "each upgrade's own"
        most = held.adds and ("own + " .. number(held.adds)) or "no cap"
    end
    rows[#rows + 1] = { key = "max", cells = {
        source = BOLD .. ((frame.args.total and frame.args.total ~= "") and frame.args.total or "Max level") .. BOLD,
        applies = applies, system = "", adds = base, most = BOLD .. most .. BOLD } }
    -- The rows a rule reaches where it reaches only some, or the ones it leaves out.
    for _, part in ipairs({ { "appliesTo", "Applies to" }, { "exemptNames", "Not raised" } }) do
        local listed = list(held[part[1]])
        if #listed > 0 and not (column and part[1] == "appliesTo") then
            rows[#rows + 1] = { key = part[1], cells = {
                source = part[2], system = table.concat(listed, ", "), adds = "", most = "" } }
        end
    end
    local columns = { { id = "source", head = "Source" } }
    if column then columns[#columns + 1] = { id = "applies", head = head } end
    for _, one in ipairs({ { id = "system", head = "System" }, { id = "adds", head = "Adds" },
        { id = "most", head = "Up to" } }) do columns[#columns + 1] = one end
    local caption = frame.args.caption
    return frame:preprocess(T.draw(frame, { name = frame.args.name or "max", form = "table", class = "wikitable mw-collapsible",
        caption = (caption and caption ~= "") and caption or "Max Level", level = false,
        columns = columns, rows = rows }))
end

--- The table of one entry, closed until a reader opens it, inside another module's cell.
function p.folded(subject, name, caption, total)
    return p.table(mw.getCurrentFrame():newChild { title = "Module:Max Level", args = {
        subject = subject, name = name, caption = caption, total = total, collapsed = "yes" } })
end

function p.base(frame)
    local base = entry(frame).base
    return base and frame:preprocess(number(base)) or "each upgrade's own"
end

function p.applies(frame)
    return reached(entry(frame))
end

function p.most(frame)
    local most = entry(frame).most
    return most and frame:preprocess(number(most)) or "no cap"
end

return p
