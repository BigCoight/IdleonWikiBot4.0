local p = {}

-- The stamp block's parameters, in the order `{{stampdata}}` reads them, paired
-- with the `StampData` column that fills each.
--
-- **Read off a page, not guessed.** Sword Stamp is called with
-- `stype=BaseDmg|ftype=add|x1=1|x2=0|i4=5|material=Spore Cap|i6=3|i7=5|i8=10|
-- i9=1.2|i10=0|i11={} Base Damage|i12=3`, and every one of the thirteen matches
-- a column of our row for `StampA1`. The `i` names are positions in the game's
-- own stamp row, which is why they say nothing.
local STAMP = {
    { 'stype', 'EffectCode' },
    { 'ftype', 'ScalingFunc' },
    { 'x1', 'ScalingX1' },
    { 'x2', 'ScalingX2' },
    { 'i4', 'UpgradeInterval' },
    -- `material` is filled from the join below, not from this column: the
    -- column holds `Grasslands1` and the template wants `Spore Cap`.
    { 'i6', 'MaterialCostBase' },
    { 'i7', 'MaterialCostGrowth' },
    { 'i8', 'CoinCostBase' },
    { 'i9', 'CoinCostGrowth' },
    { 'i10', 'OverlevelSkill' },
    { 'i11', 'UpgradeText' },
    { 'i12', 'MaterialTextOffset' },
}

-- A trap box's tier times are seconds here and minutes there. Checked on
-- Cardboard Traps: 1200, 3600, 28800 and 72000 are the 20, 60, 480 and 1200 the
-- page is written with.
local SECONDS_PER_MINUTE = 60

local function nameKey(text)
    return (text:gsub("'", ''))
end

local function item(given)
    local where
    if given and given ~= '' then
        where = 'InternalName="' .. given .. '"'
    else
        where = 'NameKey="' .. nameKey(mw.title.getCurrentTitle().text) .. '"'
    end
    return mw.ext.cargo.query('ItemData', 'InternalName,Name',
                              { where = where, limit = '2' })
end

local function one_row(table_name, fields, internal)
    local got = mw.ext.cargo.query(table_name, fields,
        { where = 'Item="' .. internal .. '"', limit = '1' })
    return got[1]
end

local function statue(internal)
    local row = one_row('StatueData', 'BonusPerLevel,Effect', internal)
    if row == nil then return nil end
    return '{{Statuedata|' .. (row.BonusPerLevel or '0') ..
        '|' .. (row.Effect or '') .. '}}'
end

local function golden_food(internal)
    local row = one_row('GoldenFoods', 'Amount,Effect', internal)
    if row == nil then return nil end
    return '{{gfoodbonus|' .. (row.Amount or '0') ..
        '|' .. (row.Effect or '') .. '}}'
end

local function stamp(internal)
    local wanted = { 'MaterialItem' }
    for _, pair in ipairs(STAMP) do wanted[#wanted + 1] = pair[2] end
    local row = one_row('StampData', table.concat(wanted, ','), internal)
    if row == nil then return nil end
    local out = { '{{stampdata' }
    for _, pair in ipairs(STAMP) do
        out[#out + 1] = '|' .. pair[1] .. '=' .. (row[pair[2]] or '')
        if pair[1] == 'i4' then
            -- The material by the name a reader knows it under, which is what
            -- the hand-written calls pass.
            local material = row.MaterialItem or ''
            if material ~= '' then
                local got = mw.ext.cargo.query('ItemData', 'Name',
                    { where = 'InternalName="' .. material .. '"', limit = '1' })
                if got[1] then material = got[1].Name end
            end
            out[#out + 1] = '|material=' .. material
        end
    end
    out[#out + 1] = '}}'
    return table.concat(out)
end

local function traps(internal)
    local rows = mw.ext.cargo.query('TrapBoxTiers', 'Time,QtyX,ExpX,ShinyX',
        {
            where = 'Item="' .. internal .. '"',
            orderBy = 'Ordering',
            limit = '100',
        })
    if #rows == 0 then return nil end
    local out = {
        '{| class="wikitable mw-collapsible sortable" id="Trap Efficiency"',
        '|+Trap Data',
        '!Time',
        '!Qty Multi',
        '!XP Multi',
        '!Shiny Multi',
        '!Efficiency',
        '|-',
    }
    for _, row in ipairs(rows) do
        local minutes = (tonumber(row.Time) or 0) / SECONDS_PER_MINUTE
        local shiny = tonumber(row.ShinyX) or 0
        -- `shiny` is left off where it is zero, as the hand-written rows leave
        -- it off: `{{Traps/row}}` draws the cell only when it is given, and a
        -- `0x` in a multiplier column reads as a trap that gives nothing.
        out[#out + 1] = '{{Traps/row||minutes=' .. string.format('%g', minutes) ..
            '|qty=' .. (row.QtyX or '1') ..
            '|xp=' .. (row.ExpX or '1') ..
            (shiny ~= 0 and ('|shiny=' .. row.ShinyX) or '') .. '}}'
    end
    out[#out + 1] = '|}'
    return table.concat(out, '\n')
end

function p.render(frame)
    local given = frame.args[1] or frame.args.item or ''
    local found = item(given)
    if #found == 0 then
        return '<strong class="error">No ItemData row for ' ..
            (given ~= '' and given or mw.title.getCurrentTitle().text) ..
            '. Pass the internal name as the first argument.</strong>' ..
            '[[Category:Item pages with no data]]'
    end
    if #found > 1 then
        local names = {}
        for _, got in ipairs(found) do names[#names + 1] = got.InternalName end
        return '<strong class="error">' .. #found .. ' items are called ' ..
            mw.title.getCurrentTitle().text .. ': ' .. table.concat(names, ', ') ..
            '. Pass one as the first argument.</strong>' ..
            '[[Category:Item pages with no data]]'
    end
    local internal = found[1].InternalName
    -- Appended one at a time rather than gathered into a table literal: a
    -- literal holding nils has a hole, `ipairs` stops at the first one, and an
    -- item is exactly one of these kinds -- so the first entry is nil on almost
    -- every page and the loop would end before reaching the section that
    -- exists.
    local parts = {}
    for _, make in ipairs({ stamp, statue, golden_food, traps }) do
        local part = make(internal)
        if part ~= nil then parts[#parts + 1] = part end
    end
    if #parts == 0 then
        -- Silent. Most items have no section of their own, and 2,200 pages
        -- saying so is 2,200 lines of nothing.
        return ''
    end
    return frame:preprocess(table.concat(parts, '\n'))
end

return p
