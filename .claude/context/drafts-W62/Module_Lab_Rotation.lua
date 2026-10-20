require("strict")

local Random = require("Module:Random")
local T = require("Module:GameTable")
local Pacific = require("Module:Pacific Time")

local p = {}

--- The data page this module reads: the chips, the jewels and the week's rule, from the game.
local SUBJECT = "Lab Rotation"

local loaded = nil

--- The rule, the chips and the jewels, read once per page.
--- @return { rule: table, chips: table[], jewels: table[] }
local function data()
    if not loaded then
        loaded = {
            rule = T.values(SUBJECT, "roll"),
            chips = T.rows(SUBJECT, "chips"),
            jewels = T.rows(SUBJECT, "jewels"),
        }
    end
    return loaded
end

--- Gets the current week
--- @return integer
local function getCurrentWeek()
    return math.floor(os.time() / data().rule.weekSeconds)
end

--- The row named `item`, from the chips or the jewels.
--- @param item string
--- @return table|nil, boolean
local function find(item)
    item = item:lower()
    for _, list in ipairs({ "chips", "jewels" }) do
        for _, row in ipairs(data()[list]) do
            if row.name:lower() == item then
                return row, list == "jewels"
            end
        end
    end
    return nil, false
end

--- Formats a week into the Pacific time it starts at.
--- @param week integer
--- @return string
local function formatDate(week)
    return Pacific.format(week * data().rule.weekSeconds)
end

--- The game's roll: `floor(scale * draw) mod pool` for one seed.
local function roll(seed, pool)
    return math.floor(Random:new(seed):rand() * data().rule.rollScale) % pool
end

--- What a slot rolls in a week, before the swap: the index in its list, from 0.
--- @param week integer
--- @param slot integer 1 and 2 are chips, 3 the jewel
--- @return integer
local function rolled(week, slot)
    local d = data()
    local r = d.rule
    local pool = (slot == 3) and #d.jewels or (slot == 1) and (#d.chips - r.chipOneShort) or #d.chips
    local base = week + r.slotStep * (slot - 1)
    local item = roll(week + r.slotSeeds[slot], pool)
    local before, after = roll(base - 1, pool), roll(base + 1, pool)
    if item == before then
        for n = 1, r.rerollAttempts do
            local again = roll(base + r.rerollStep * n, pool)
            if again ~= before and again ~= after then
                return again
            end
        end
    end
    return item
end

--- Gets what a slot shows in a week: one entry, or two where Laboratory Bling decides.
--- Each entry is a row (`name`, `file`) with `why`, the reason it shows, where there is one.
--- @param week integer The week
--- @param slot integer The item slot
function p._getItem(week, slot)
    local d = data()
    local list = (slot == 3) and d.jewels or d.chips
    local row = list[rolled(week, slot) + 1]
    if row.swapWhen == "always" then
        local shown = list[row.swap + 1]
        return { { name = shown.name, file = shown.file, why = string.format(
            "The roll is %s, which the Chip Repository never sells; it shows %s, %d places earlier in the list.",
            row.name, shown.name, row.index - shown.index) } }
    elseif row.swapWhen == "withoutBling" then
        local shown = list[row.swap + 1]
        return {
            { name = row.name, file = row.file, why = string.format("Shown with %s bought (Jade Emporium).", d.rule.bling) },
            { name = shown.name, file = shown.file, why = string.format("Shown without %s.", d.rule.bling) },
        }
    end
    return { { name = row.name, file = row.file } }
end

--- One slot's entries as wikitext, each with its tooltip where it has a reason.
local function entries(frame, items, size)
    local ret = mw.html.create("div")
    for i, item in ipairs(items) do
        if i > 1 then
            ret:wikitext("<br>")
        end
        local span = ret:tag("span"):addClass("lab-rotation-item")
            :wikitext(string.format("[[File:%s|%s]] %s", item.file, size, item.name))
        if item.why then
            span:wikitext(frame:expandTemplate({ title = "Tooltip", args = { item.why, "*" } }))
        end
    end
    return tostring(ret)
end

--- Template entry point for querying what items are currently in the shop.
--- @param frame table
--- @return string
function p.what(frame)
    local args = frame.args
    local offset = tonumber(args.offset) or 0
    local week = tonumber(args.week) or getCurrentWeek()
    local slot = tonumber(args.slot) or 1
    return entries(frame, p._getItem(week + offset, slot), "32px")
end

--- Module entry point for querying what items are currently in the shop.
--- @param args { slot: integer, week?: integer, offset?: integer }
--- @return string
function p._what(args)
    return p.what({ args = args, expandTemplate = function(_, t) return "" end })
end

--- The most weeks `when` looks ahead.
local SEARCH_WEEKS = 520

--- Template entry point for querying when an item will be available next.
--- @param frame table
--- @return string
function p.when(frame)
    return p._when(frame.args)
end

--- Module entry point for querying when an item will be available next.
--- @param args { [1]: string }
--- @return string
function p._when(args)
    local row, jewel = find(args[1])
    assert(row ~= nil, "Invalid item name: " .. args[1])
    if row.swapWhen == "always" then
        return "Never sold in the Chip Repository"
    end
    local slots = jewel and { 3 } or row.slots
    local now = getCurrentWeek()
    for week = now, now + SEARCH_WEEKS do
        for _, slot in ipairs(slots) do
            for _, item in ipairs(p._getItem(week, slot)) do
                if item.name == row.name then
                    local ret = mw.html.create("div")
                    ret:tag("div"):wikitext(formatDate(week))
                    if week == now then
                        ret:tag("div"):wikitext("Currently Available")
                    else
                        ret:tag("span"):tag("span"):wikitext("(in "):done():tag("time"):addClass("countdown-timer"):attr(
                            "data-timestamp",
                            week * data().rule.weekSeconds
                        ):attr("data-mode", "labeled"):attr("data-min-unit", "d"):done():tag("span"):wikitext(")")
                    end
                    return tostring(ret)
                end
            end
        end
    end
    return "Not in the next " .. SEARCH_WEEKS .. " weeks"
end

--- Template entry point for the date a week starts.
--- @param frame table The template frame
--- @return string
function p.date(frame)
    return p._date(frame.args)
end

--- Module entry point for the date a week starts.
--- @param args { week?: integer, offset?: integer }
--- @return string
function p._date(args)
    local week = tonumber(args.week) or getCurrentWeek()
    local offset = tonumber(args.offset) or 0
    return formatDate(week + offset)
end

--- The rotation as one table: `weeks` rows from `from` weeks away (0 is this week).
--- @param frame table
--- @return string
function p.table(frame)
    local args = frame.args
    local weeks = tonumber(args.weeks) or 100
    local from = tonumber(args.from) or 0
    local now = tonumber(args.week) or getCurrentWeek()
    local out = {
        '{| class="wikitable' .. ((args.sortable == "1") and ' sortable' or '') .. '" width="100%"',
        '|+ Chip Repository Rotation (<span class="plainlinks">['
            .. tostring(mw.uri.fullUrl(mw.title.getCurrentTitle().prefixedText, "action=purge"))
            .. ' refresh]</span>)',
        "! Start (Pacific) !! Chip 1 !! Chip 2 !! Jewel",
    }
    for week = now + from, now + from + weeks - 1 do
        out[#out + 1] = "|-"
        out[#out + 1] = "| " .. formatDate(week)
            .. " || " .. entries(frame, p._getItem(week, 1), "32px")
            .. " || " .. entries(frame, p._getItem(week, 2), "32px")
            .. " || " .. entries(frame, p._getItem(week, 3), "32px")
    end
    out[#out + 1] = "|}"
    local r = data().rule
    if r.blingNote then
        out[#out + 1] = string.format("<small>%s's text: \"%s\" %s</small>", r.bling, r.blingText, r.blingNote)
    end
    return table.concat(out, "\n")
end

function p.display(frame)
    local result = p._display(frame.args)
    return frame:preprocess(result)
end

--- One slot of the display box.
local function displaySlot(label, items)
    local result = "<div style='display: flex; align-items: center; background: rgba(0,0,0,0.2); padding: 8px; border-radius: 3px;'>"
    result = result .. "<div style='min-width: 60px; font-weight: bold;'>" .. label .. "</div>"
    result = result .. "<div style='display: flex; flex-direction: column; gap: 5px;'>"
    for _, item in ipairs(items) do
        local note = item.why and ("{{Tooltip|" .. item.why .. "|*}}") or ""
        result = result .. string.format(
            "<div>[[File:%s|24px|link=]] <span style='color: #fff;'>%s</span>%s</div>", item.file, item.name, note)
    end
    return result .. "</div></div>"
end

function p._display(args)
    local offset = tonumber(args.offset) or 0
    local week = tonumber(args.week) or getCurrentWeek()

    local currentDate = formatDate(week + offset)

    local nextDate = formatDate(week + offset + 1)

    local gradientStyle =
        "background: linear-gradient(to bottom, #06111a, #061f33); border: 1px solid black; border-radius: 3px;"

    local result =
        string.format(
        '<div style="color: #fff; text-shadow: -1px 0 #000, 0 1px #000, 1px 0 #000, 0 -1px #000; margin: var(--pi-margin); width: calc(var(--pi-width) - 20px); padding: 10px; %s">',
        gradientStyle
    )

    result = result .. '<div style="text-align: center; margin-bottom: 10px;"><strong>Lab Rotation</strong><br>'
    result = result .. string.format('<span style="font-size: 0.8em;">%s</span></div>', currentDate)

    result =
        result ..
        "<div style='font-size: 0.85em; display: flex; flex-direction: column; gap: 8px; margin-bottom: 10px'>"

    result = result .. displaySlot("Slot 1:", p._getItem(week + offset, 1))
    result = result .. displaySlot("Slot 2:", p._getItem(week + offset, 2))
    result = result .. displaySlot("Slot 3:", p._getItem(week + offset, 3))

    result = result .. "</div>"

    result =
        result ..
        string.format(
            '<div style="font-size: 0.7em; text-align: center;"><strong>Next Rotation</strong><br>%s</div>',
            nextDate
        )

    result = result .. "</div>"

    return result
end

return p
