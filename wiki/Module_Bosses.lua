-- The boss pages: the infobox with one section per difficulty, the drop table
-- with one tab per difficulty, the world bosses' spawn schedules and the
-- Emperor's showdowns, all from Module:Bosses/data.json.
--
-- p.infobox    Template:BossInfobox: the fight's stats, attacks and card for each
--              difficulty the door offers, the key, the location and the
--              navigation bar
-- p.drops      Template:BossDropTable: one Template:EnemyDropTable per difficulty,
--              each saying how many times a kill rolls the list
-- p.spawns     Template:BossSpawnTable: a world boss's spawns by days waited
-- p.showdowns  Template:EmperorShowdowns: the Emperor's health and reward for
--              each showdown, then each reward by times awarded
--
-- The data lives in the tables of Module:Bosses/data.json, which IdleonWikiBot
-- writes from the game's own files: the rows, read with T.rows and T.values. Do
-- not edit that page: the next run replaces it. This module is the wiki's, and
-- IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how to change it;
-- Module:GameTable/doc lists the helpers.

local T = require('Module:GameTable')
local PerLevel = require('Module:PerLevel')
local p = T.subject('Bosses', {})

local WORLD_NUMBER = {
    ['Blunder Hills'] = 1, ['Yum-Yum Desert'] = 2, ['Yum Yum Desert'] = 2, ['Frostbite Tundra'] = 3,
    ['Hyperion Nebula'] = 4, ["Smolderin' Plateau"] = 5, ['Spirited Valley'] = 6,
    ['Shimmerfin Deep'] = 7,
}

local function given(value)
    if value == nil or value == '' then return nil end
    return value
end

--- A number written out in full: Numdisplay and Chancedisplay refuse an
--- exponent below one and a signed one above it.
local function positional(value)
    if value == nil then return '' end
    if value == math.floor(value) and math.abs(value) < 1e15 then
        return string.format('%d', value)
    end
    local text = string.format('%.15g', value)
    local mantissa, exponent = text:match('^(-?[%d%.]+)e([-+]%d+)$')
    if not mantissa then return text end
    exponent = tonumber(exponent)
    if exponent > 0 then return (text:gsub('e%+', 'e')) end
    local sign = mantissa:sub(1, 1) == '-' and '-' or ''
    local digits = mantissa:gsub('^-', ''):gsub('%.', '')
    return sign .. '0.' .. string.rep('0', -exponent - 1) .. digits
end

local function amount(value)
    if value == nil then return nil end
    return '{{Numdisplay|' .. positional(value) .. '}}'
end

local function chance(value)
    if value == nil or value <= 0 then return nil end
    return '{{Chancedisplay|' .. positional(value) .. '}}'
end

--- The template's arguments, with any given to the #invoke itself on top.
local function arguments(frame)
    local out = {}
    local parent = frame:getParent()
    if parent then
        for name, value in pairs(parent.args) do out[name] = value end
    end
    for name, value in pairs(frame.args) do out[name] = value end
    return out
end

local function onArticle()
    return mw.title.getCurrentTitle().namespace == 0
end

local function failure(message)
    return '<strong class="error">' .. message .. '</strong>'
end

--- The boss drawn on a page: named by boss=, or the page's own title.
local function bossOf(args)
    local page = given(args.boss) or mw.title.getCurrentTitle().text
    for _, one in ipairs(T.rows('Bosses', 'bosses')) do
        if one.page == page or one.boss == page then return one end
    end
    return nil, page
end

-- ---------------------------------------------------------------------------
-- The infobox
-- ---------------------------------------------------------------------------

local function data_row(label, value)
    if not value or value == '' then return '' end
    return '<data><label>' .. label .. '</label><default>' .. value .. '</default></data>'
end

local function worldLink(world)
    if not world then return nil end
    local number = WORLD_NUMBER[world]
    if not number then return '[[' .. world .. ']]' end
    return '[[Worlds#World ' .. number .. ' - ' .. world .. '|' .. world .. ']]'
end

local function zero(defence0)
    if defence0 == nil then return '' end
    return ' <span class="simple-tooltip simple-tooltip-inline tooltipstered" data-simple-tooltip="'
        .. 'Defence for no damage">(' .. amount(defence0) .. ')</span>'
end

-- ---------------------------------------------------------------------------
-- The wiki's names: Data:Boss Notes
-- ---------------------------------------------------------------------------

--- The game ships a boss's damage without names. The names are the editors',
--- one {{TableNote|attacks|<boss> <n>|name=...}} per attack on Data:Boss Notes
--- (<n> the attack's position, or "hit" for a boss that hits by a rule).
local NOTES = 'Data:Boss Notes'
local notes

local function noted()
    if not notes then
        notes = {}
        for _, one in ipairs(require('Module:Notes').read(NOTES, 'TableNote').notes) do
            if one.args[1] == 'attacks' and given(one.args[2]) then notes[mw.text.trim(one.args[2])] = one.args end
        end
    end
    return notes
end

--- The wiki's name for one of a boss's attacks, or nil.
local function named(boss, row)
    local args = noted()[boss.page .. ' ' .. row]
    return args and given(args.name) or nil
end

--- A red line for each of this boss's notes that names no attack it has.
local function strays(boss)
    local rows, out = { hit = boss.hit ~= nil }, {}
    for _, difficulty in ipairs(boss.difficulties) do
        for number, _ in ipairs(difficulty.attacks) do rows[tostring(number)] = true end
    end
    local prefix = boss.page .. ' '
    for key, _ in pairs(noted()) do
        if key:sub(1, #prefix) == prefix and not rows[key:sub(#prefix + 1)] then
            out[#out + 1] = '<span class="error">' .. NOTES .. ': TableNote attacks|' .. mw.text.nowiki(key)
                .. ' matches no attack</span>'
        end
    end
    table.sort(out)
    return table.concat(out, '<br>')
end

--- The attacks group: each attack's damage from the game's list, or the rule
--- a boss hits by where it has no list, under the wiki's name where a note gives one.
local function attacks(boss, difficulty, index)
    local out = { '<group><header>{{Icons|Attack Icon|17|text=Attacks}}</header>' }
    local wiki = false
    local function label(row, fallback)
        local name = named(boss, row)
        if name then wiki = true end
        return name or fallback
    end
    for number, attack in ipairs(difficulty.attacks) do
        out[#out + 1] = data_row(label(number, 'Attack ' .. number), amount(attack.damage) .. zero(attack.defence0))
    end
    local hit = boss.hit
    if hit and hit.kind == 'round' then
        out[#out + 1] = data_row(label('hit', 'Hit'), 'A hit ends the round')
    elseif hit and hit.kind == 'minions' then
        out[#out + 1] = data_row(label('hit', 'Minions'),
            '[[' .. hit.name .. ']] ' .. amount(hit.damage) .. zero(hit.defence0))
        out[#out + 1] = data_row('Healing', string.format('A %s alive %s seconds heals the boss %s%% of its health',
            hit.name, amount(hit.seconds), amount(hit.heal[index])))
    elseif hit and hit.kind == 'share' then
        out[#out + 1] = data_row(label('hit', 'Hits'),
            string.format('%s%% of your max HP (at most %s), whatever your defence; each hit heals the boss %s%%',
                amount(hit.share * 100), amount(hit.cap), amount(hit.heal * 100)))
    end
    if wiki then
        out[#out + 1] = '<data><default><small>Attack names are the wiki\'s, from [[' .. NOTES
            .. ']]; the game ships the damage alone.</small></default></data>'
    end
    out[#out + 1] = '</group>'
    return table.concat(out)
end

local function section(boss, difficulty, index, label)
    local out = {}
    if label then out[#out + 1] = '<section><label>' .. difficulty.label .. '</label>' end
    out[#out + 1] = '<image><default>[[File:' .. difficulty.image .. ']]</default></image>'
    out[#out + 1] = '<group row-items="2"><header>' .. difficulty.label .. ' Boss Stats</header>'
    local health = amount(difficulty.health)
    if boss.hit and boss.hit.kind == 'share' then
        health = health .. ' ×' .. amount(T.values('Bosses', 'values').showdowns.ratio) .. ' per showdown won'
    end
    out[#out + 1] = data_row('{{Icons|HP Icon|18|text=Health}}', health)
    out[#out + 1] = data_row('Experience', amount(difficulty.exp))
    if difficulty.accuracy then
        out[#out + 1] = data_row('{{Icons|Accuracy Icon|15|text=5% Accuracy}}', amount(difficulty.accuracy[1]))
        out[#out + 1] = data_row('100% Accuracy', amount(difficulty.accuracy[2]))
    end
    if difficulty.keys and boss.keyItem then
        out[#out + 1] = data_row('Keys', amount(difficulty.keys) .. ' {{ItemDisplay|' .. boss.keyItem.name .. '|24px}}')
    end
    out[#out + 1] = '</group>'
    out[#out + 1] = attacks(boss, difficulty, index)
    local card = difficulty.card
    if card then
        out[#out + 1] = '<group><header>Card Info</header>'
        out[#out + 1] = data_row('Card', '{{ItemDisplay|' .. card.name .. '|24px}}')
        out[#out + 1] = data_row('Effect', (card.effect:gsub('{', positional(card.bonus))))
        out[#out + 1] = data_row('Dropchance', chance(card.chance))
        out[#out + 1] = '</group>'
    end
    if label then out[#out + 1] = '</section>' end
    return table.concat(out)
end

local function nav(id)
    local found = mw.ext.cargo.query('EnemyData', 'Prev,Next', { where = 'Id="' .. id .. '"', limit = 1 })[1]
    if not found then return '' end
    local prev, next = given(found.Prev), given(found.Next)
    local function side(name)
        local icon = mw.title.new('File:' .. name .. '_icon.png')
        if icon and icon.file and icon.file.exists then
            return string.format('[[File:%s_icon.png|16px|link=%s]] [[%s]]', name, name, name)
        end
        return string.format('[[%s]]', name)
    end
    local left = prev and (string.format('[[File:ArrowLeft.png|15px|link=%s]]', prev) .. side(prev)) or ''
    local right = next and (side(next) .. string.format('[[File:ArrowRight.png|15px|link=%s]]', next)) or ''
    return string.format("<div class='EnemyNav'><div class='EnemyNavLeft'>%s</div>"
        .. "<div class='EnemyNavCenter'>Enemies</div><div class='EnemyNavRight'>%s</div></div>", left, right)
end

function p.infobox(frame)
    local boss, page = bossOf(arguments(frame))
    if not boss then return failure('No boss in Module:Bosses/data.json has the article "' .. page .. '".') end
    local out = { '<templatestyles src="Template:Infobox/styles.css" /><infobox><title><default>' .. boss.page .. '</default></title>' }
    local many = #boss.difficulties > 1
    if many then out[#out + 1] = '<panel>' end
    for index, difficulty in ipairs(boss.difficulties) do
        out[#out + 1] = section(boss, difficulty, index, many)
    end
    if many then out[#out + 1] = '</panel>' end
    out[#out + 1] = '<group><header>Location</header>'
    out[#out + 1] = data_row('World', worldLink(boss.world))
    out[#out + 1] = data_row('Area', boss.area and ('{{Area|' .. boss.area .. '}}') or nil)
    out[#out + 1] = '</group></infobox>'
    local first = boss.difficulties[1]
    local after = { nav(first.id), strays(boss) }
    after[#after + 1] = '{{#seo:|image=' .. first.image .. '|description=Health: ' .. positional(first.health)
        .. '&#10;World: ' .. (boss.world or '') .. '}}'
    if onArticle() then after[#after + 1] = '[[Category:World Bosses]]' end
    return frame:preprocess(table.concat(out) .. table.concat(after, '\n'))
end

-- ---------------------------------------------------------------------------
-- The drop table
-- ---------------------------------------------------------------------------

function p.drops(frame)
    local boss, page = bossOf(arguments(frame))
    if not boss then return failure('No boss in Module:Bosses/data.json has the article "' .. page .. '".') end
    local function table_for(difficulty)
        return '{{EnemyDropTable|id=' .. difficulty.id .. '|rolls=' .. (boss.rolls or 1) .. '}}'
    end
    if #boss.difficulties == 1 then return frame:preprocess(table_for(boss.difficulties[1])) end
    local tabs = {}
    for _, difficulty in ipairs(boss.difficulties) do
        tabs[#tabs + 1] = difficulty.label .. ' Difficulty=\n' .. table_for(difficulty)
    end
    return frame:preprocess('<tabber>\n' .. table.concat(tabs, '\n|-|\n') .. '\n</tabber>')
end

-- ---------------------------------------------------------------------------
-- World bosses and showdowns
-- ---------------------------------------------------------------------------

function p.spawns(frame)
    local args = arguments(frame)
    local name = given(args.boss) or mw.title.getCurrentTitle().text
    for _, one in ipairs(T.rows('Bosses', 'worldBosses')) do
        if one.name == name or one.id == name then
            local rows = {}
            for _, row in ipairs(one.schedule) do
                rows[#rows + 1] = { key = row.spawns, cells = { spawns = amount(row.spawns), days = amount(row.days),
                    per = amount(row.days / row.spawns) } }
            end
            return T.draw(frame, { name = 'spawns', rows = rows, columns = { { id = 'spawns', head = 'Spawns' },
                { id = 'days', head = 'Days' }, { id = 'per', head = 'Days per Spawn' } } })
        end
    end
    return failure('No world boss in Module:Bosses/data.json is named "' .. name .. '".')
end

-- Each reward once, by how many times it has been awarded: the game's text
-- with `$` and `{` its total, `}` one plus it in hundredths, which the row's
-- box computes; and how many showdowns of a cycle award it.
local function rewards(frame, showdowns)
    if not showdowns.bonuses then return '' end
    local rows = {}
    for at, one in ipairs(showdowns.bonuses) do
        local fill = {}
        if one.curve then
            fill['{'], fill['$'] = PerLevel.text(one.curve), PerLevel.text(one.curve)
            fill['}'] = PerLevel.text(one.curve, 'multi')
        end
        rows[#rows + 1] = { key = string.format('reward%d', at), cells = { reward = T.text(one.text, fill),
            often = string.format('%d of every %d', one.perCycle, showdowns.cycle) } }
    end
    return T.draw(frame, { name = 'rewards', caption = 'Each reward by times awarded', rows = rows, columns = {
        { id = 'reward', head = 'Reward' }, { id = 'often', head = 'Showdowns Awarding It' } } })
end

function p.showdowns(frame)
    local showdowns = T.values('Bosses', 'values').showdowns
    if not showdowns then return failure('Module:Bosses/data.json holds no showdowns.') end
    local rows = {}
    for _, row in ipairs(showdowns.rows) do
        rows[#rows + 1] = { key = row.showdown, cells = { showdown = amount(row.showdown), health = amount(row.health),
            reward = row.reward or '&mdash;' } }
    end
    -- Any showdown from the bot's formulas, past the listed rows too.
    local box = ''
    if showdowns.healthFormula and showdowns.rewardFormula and showdowns.rewards then
        local rewards = {}
        for _, one in ipairs(showdowns.rewards) do rewards[#rewards + 1] = one or '' end
        box = T.atLevel({ name = 'showdowns', label = 'Showdown', outputs = {
            { label = 'Health', formula = showdowns.healthFormula },
            { label = 'Reward', formula = showdowns.rewardFormula, format = 'pick', choices = rewards } } })
    end
    -- #rows is 0 on mw.loadJsonData's read-only table: the rows drawn are counted.
    return box .. T.draw(frame, { name = 'showdowns', class = 'wikitable mw-collapsible mw-collapsed',
        caption = string.format('The first %d showdowns', #rows), rows = rows, columns = {
            { id = 'showdown', head = 'Showdown' }, { id = 'health', head = 'Health' }, { id = 'reward', head = 'Reward' } } })
        .. rewards(frame, showdowns)
end

return p