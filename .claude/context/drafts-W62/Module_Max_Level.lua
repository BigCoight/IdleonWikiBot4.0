-- What raises a max level past its base, from a subject's data page.
--
--   {{#invoke:Max Level|sources|subject=Divinity|name=blessing}}
--   {{#invoke:Max Level|base|subject=Divinity|name=blessing}}   -> 100
--   {{#invoke:Max Level|most|subject=Divinity|name=blessing}}   -> the max with every source at its most, or "no top"
--
-- The subject publishes `max_levels` values, one entry per max level (`name`): its base, its
-- most (empty where a source has no top) and each source with its system, its page, the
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

--- What one source adds, in the wiki's per-level notation.
local function adds(one)
    if one.fixed then
        return "+" .. number(one.fixed)
    elseif one.perLevel then
        local text = "+{" .. number(one.perLevel) .. " per level}"
        if one.mostLevels then
            text = text .. ", up to +" .. number(one.most)
        end
        return text
    elseif one.approaches then
        return "approaching +" .. number(one.approaches)
    end
    return ""
end

function p.sources(frame)
    local held = entry(frame)
    local items = {}
    for _, one in ipairs(held.sources) do
        local name = one.page and ("[[" .. one.page .. "|" .. one.name .. "]]") or one.name
        local system = (one.system and one.system ~= one.name) and (" (" .. one.system .. ")") or ""
        local tip = ""
        if one.text then
            -- The game's text, its mark filled with what the source adds.
            local filled = one.text:gsub("@", " "):gsub("%s+", " "):gsub("[{$]", function()
                return one.fixed and string.format("%.15g", one.fixed)
                    or one.perLevel and ("{" .. string.format("%.15g", one.perLevel) .. " per level}")
                    or one.approaches and string.format("%.15g", one.approaches) or ""
            end)
            tip = "{{Tooltip|" .. mw.text.nowiki(filled) .. "|*}}"
        end
        items[#items + 1] = "* " .. name .. system .. tip .. ": " .. adds(one)
    end
    return frame:preprocess(table.concat(items, "\n"))
end

function p.base(frame)
    return frame:preprocess(number(entry(frame).base))
end

function p.most(frame)
    local most = entry(frame).most
    return most and frame:preprocess(number(most)) or "no top"
end

return p
