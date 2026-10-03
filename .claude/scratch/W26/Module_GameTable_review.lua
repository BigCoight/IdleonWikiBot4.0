-- One sample card from a bot table, for the review sheet
-- (User:BigCoight/sandbox/Card Review): the page the maintainer reads to judge
-- how every bot table's cards look, drawn by the real modules and stylesheet.
--
--   {{#invoke:GameTable/review|card|gt_module=Anvil|gt_fn=tab|tab=1}}
--
-- gt_module and gt_fn name the subject module and its function; every other
-- argument is the subject's own, passed both as the function's arguments and
-- as its caller's (a subject reading frame:getParent().args finds them too).
-- The first table the function draws is cut to its first cards (gt_rows,
-- default 1), with any group heading before them, and any further tables are
-- left out; a board
-- (p.cards) is drawn whole. Section headings the function writes (a period
-- per table) are dropped. Notes on the rows cut away are not reported as stray.
--
-- DRAFT draws through Module:GameTable/sandbox, and a subject listed in
-- DRAFT_SUBJECTS through its /sandbox copy: changes shown on the sheet before
-- they are published. With DRAFT false the sheet draws the live modules.

local p = {}

local DRAFT = false
local DRAFT_SUBJECTS = { Alchemy = true, Anvil = true, Breeding = true, Caverns = true, Colosseum = true, Construction = true, Dungeon = true, Dungeons = true, Events = true, Laboratory = true, Obols = true, Skilling = true }

local CONTROL = { gt_module = true, gt_fn = true, gt_rows = true }

-- The first `count` cards, with the group headings among them; at most
-- count + 1 rows where a table writes its rows raw (a row opening with its
-- own heading cell).
local function firstCards(rows, count)
    local out, cards = {}, 0
    for _, row in ipairs(rows or {}) do
        out[#out + 1] = row
        if not row.raw then cards = cards + 1 end
        if cards == count or #out == count + 1 then break end
    end
    return out
end

function p.card(frame)
    local name = mw.text.trim(frame.args.gt_module or '')
    local fn = mw.text.trim(frame.args.gt_fn or '')
    if name == '' or fn == '' then
        return '<strong class="error">Module:GameTable/review: gt_module and gt_fn are needed</strong>'
    end
    local count = math.max(1, math.floor(tonumber(frame.args.gt_rows) or 1))
    local T = require(DRAFT and 'Module:GameTable/sandbox' or 'Module:GameTable')
    local draw, drawn = T.draw, false
    T.draw = function(f, spec)
        if drawn then return '' end
        drawn = true
        spec.rows = firstCards(spec.rows, count)
        if spec.notes then
            local reader = spec.notes
            spec.notes = { get = reader.get, problems = function() return {} end }
        end
        return draw(f, spec)
    end
    package.loaded['Module:GameTable'] = T
    local ok, subject = pcall(require, 'Module:' .. name .. ((DRAFT and DRAFT_SUBJECTS[name]) and '/sandbox' or ''))
    if not ok or type(subject) ~= 'table' or type(subject[fn]) ~= 'function' then
        return '<strong class="error">Module:GameTable/review: no function ' .. mw.text.nowiki(name .. '.' .. fn) ..
            '</strong>'
    end
    local args = {}
    for key, value in pairs(frame.args) do
        if not CONTROL[key] then args[key] = value end
    end
    local child = frame:newChild { title = 'Module:' .. name, args = args }
    local drew, out = pcall(subject[fn], child)
    if not drew then
        return '<strong class="error">Module:GameTable/review: ' .. mw.text.nowiki(name .. '.' .. fn .. ': ' ..
            tostring(out)) .. '</strong>'
    end
    -- A heading line the subject writes: dropped, so the sheet's own headings
    -- stay the only ones.
    local kept = {}
    for line in mw.text.gsplit(tostring(out), '\n', true) do
        if not line:match('^=+.-=+%s*$') then kept[#kept + 1] = line end
    end
    out = table.concat(kept, '\n')
    return mw.text.trim(out)
end

return p
