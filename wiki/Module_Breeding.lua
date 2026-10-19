-- Module:Breeding: lays out the tables of Module:Breeding/data.json.
--
-- IdleonWikiBot writes the data page from the game's own files: the rows, and
-- nothing about how they look. This module is the wiki's: it says how each
-- table looks, and IdleonWikiBot never rewrites it. Help:Bot Data/Modules shows how
-- to change a table, with worked examples; Module:GameTable/doc lists every
-- option.
--
-- An article draws a table with {{#invoke:Breeding|<table>}}. The tables:
-- genetics, territories, spices, arena, crucible, eggs, hearts, shinyLevels, arenaWaves,
-- mobs, upgrades.

local T = require('Module:GameTable')

-- The game's gene types, as the wiki names them. The fourth type (Shiny's) has
-- no name anyone has settled on, and is a dash.
local TYPES = { Red = 'Fighter', Green = 'Forager', Special = 'Special', Unsure = '&mdash;' }

-- A multiplier: to two decimals below 100 (1.25x), whole and grouped from 100 (1,379x).
local function times(_, drawn, value)
    if type(value) ~= 'number' then return drawn end
    if value >= 100 then
        return mw.language.getContentLanguage():formatNum(math.floor(value + 0.5)) .. 'x'
    end
    return (string.format('%.2f', value):gsub('0+$', ''):gsub('%.$', '')) .. 'x'
end

local layout = {}

layout.genetics = {
    caption = 'Genetics',
    collapsible = true,
    sortable = true,
    columns = {
        {
            kind = 'template',
            head = 'style="min-width:160px;"|Genetic',
            id = 'genetic',
            template = 'Icons',
            args = { '{name} Genetics' },
            named = { text = '{name}' },
        },
        {
            kind = 'plain', head = 'Type', id = 'type', field = 'type',
            draw = function(row, drawn) return TYPES[row.type] or drawn end,
        },
        { kind = 'amount', head = 'Cooldown', id = 'cooldown', field = 'cooldown' },
        {
            kind = 'text',
            head = 'Genetic Effects',
            id = 'effects',
            field = 'fighting',
            before = "'''Fighting/Primary: '''",
            ['then'] = { { kind = 'text', field = 'secondary', before = "<br/>'''Secondary: '''" } },
        },
    },
}

-- A territory's name is the wiki's: the territory= of its note on this table.
layout.territories = {
    caption = 'Territory Fights',
    collapsed = true,
    columns = {
        -- The game's name for the territory first: it is the card's title.
        { kind = 'plain', head = 'Group Name', id = 'group', field = 'group' },
        { kind = 'note', head = 'Territory Name', id = 'territory' },
        { kind = 'amount', head = 'Total Health', id = 'health', field = 'health' },
        {
            kind = 'list', head = 'Enemies', id = 'enemies', field = 'enemies', sep = ', ',
            each = { kind = 'plain', field = 'name' },
        },
    },
}

-- The spice a territory forages, and its picture, are named after the
-- territory's note.
layout.spices = {
    caption = 'Territory & Spices',
    collapsed = true,
    columns = {
        {
            kind = 'plain',
            head = 'Territory Name',
            id = 'territory',
            noted = { note = 'territory', table = 'territories' },
        },
        { kind = 'amount', head = 'Forage Amount', id = 'forage', field = 'forage' },
        {
            kind = 'picture',
            head = 'Foraged Spice',
            id = 'spice',
            noted = { note = 'territory', table = 'territories', format = '{} Spice.png' },
            ['then'] = {
                {
                    kind = 'plain',
                    before = ' ',
                    noted = { note = 'territory', table = 'territories', format = '{} Spice' },
                },
            },
        },
    },
}

-- The game writes the rewards in capitals, a bar for a line break.
layout.arena = {
    caption = 'Arena Bonuses',
    columns = {
        { kind = 'amount', head = 'Rounds Defeated', id = 'rounds', field = 'round', empty = '' },
        { kind = 'name', head = 'Reward Unlocked', id = 'reward', field = 'reward' },
    },
}

-- The Crucible Mode's bonuses: the same rewards, by the best Crucible round.
layout.crucible = {
    caption = 'Crucible Bonuses',
    columns = {
        { kind = 'amount', head = 'Rounds Defeated', id = 'rounds', field = 'round', empty = '' },
        { kind = 'name', head = 'Reward Unlocked', id = 'reward', field = 'reward' },
    },
}

-- A rarity's name is the wiki's: the egg= of its note, else Rarity <n>.
layout.eggs = {
    caption = 'Egg Rarity',
    collapsible = true,
    columns = {
        {
            kind = 'picture',
            head = 'Egg',
            id = 'rarity',
            field = 'picture',
            link = false,
            ['then'] = { {
                kind = 'plain', before = ' ', noted = { note = 'egg' },
                draw = function(row, drawn) return drawn ~= '' and drawn or ('Rarity ' .. row.rarity) end,
            } },
        },
        { kind = 'number', head = 'Base Exp', id = 'exp', field = 'exp', format = '%.2f' },
        { kind = 'plain', head = 'Mob Power Cap', id = 'power', field = 'power', draw = times },
        { kind = 'plain', head = 'Next Mob Chance', id = 'nextPet', field = 'nextPet', draw = times },
        { kind = 'chance', head = 'Chance To Rank Up', id = 'rankUp', field = 'rankUp' },
    },
}

layout.hearts = {
    caption = 'Breedability',
    form = 'table',
    collapsible = true,
    columns = {
        { kind = 'picture', head = 'Image', id = 'image', field = 'picture' },
        { kind = 'number', head = 'Heart', id = 'heart', field = 'heart', format = '%d' },
        { kind = 'number', head = 'Multi Required', id = 'multi', field = 'multi', format = '%.2f' },
        { kind = 'amount', head = 'Days to Obtain', id = 'breedability', field = 'breedability' },
    },
}

layout.shinyLevels = {
    caption = 'Shiny Mobs',
    per_row = 5,
    columns = {
        { kind = 'number', head = 'Level', id = 'level', field = 'level', format = '%d' },
        { kind = 'amount', head = 'Days to Obtain', id = 'days', field = 'days' },
    },
}

-- The fifty waves the arena repeats, their health summed for each of the first
-- four cycles.
layout.arenaWaves = {
    caption = 'Pet Arena First 200 Waves',
    class_name = 'wikitable mw-collapsed mw-collapsible',
    head = false,
    head_rows = { "!rowspan='2'|Wave!!rowspan='2'|Enemies!!colspan='4'|Wave Adjusted HP Totals", '!+0!!+50!!+100!!+150' },
    columns = {
        { kind = 'number', field = 'wave', format = '%d' },
        { kind = 'list', id = 'enemies', field = 'enemies', sep = ', ', each = { kind = 'plain' } },
        {
            kind = 'spread',
            id = 'hp',
            field = 'health',
            each = { kind = 'amount' },
            heads = { '+0', '+50', '+100', '+150' },
        },
    },
}

-- The Unlockable Mobs, a tab per world. Unlocked From is the mob bred before,
-- by its note's name= where the wiki renames it.
layout.mobs = {
    caption = 'Unlockable Mobs',
    collapsible = true,
    tabs = { field = 'world', title = 'World {value}' },
    columns = {
        { kind = 'plain', head = 'Name', id = 'name', field = 'name' },
        { kind = 'picture', head = 'Normal', id = 'normal', field = 'normal_file', size = 48, link = false },
        { kind = 'picture', head = 'Shiny', id = 'shiny', field = 'shiny_file', size = 48, link = false },
        {
            kind = 'template',
            head = 'Genetic',
            id = 'gene',
            field = 'gene',
            template = 'Icons',
            args = { '{gene} Genetics' },
            named = { text = '{gene}' },
        },
        {
            kind = 'text',
            head = 'colspan="2"|Shiny Effect',
            id = 'amount',
            field = 'shiny_amount',
            fill = { ['{'] = { kind = 'perLevel', field = 'shiny_per_level' } },
        },
        {
            kind = 'choose',
            head = 'Shiny Bonus',
            id = 'what',
            by = { field = 'shiny_kind' },
            kinds = {
                split = { kind = 'plain', field = 'shiny_what' },
                whole = { kind = 'text', field = 'shiny_what' },
            },
        },
        {
            kind = 'plain',
            head = 'Unlocked From',
            id = 'from',
            field = 'from',
            empty = '',
            noted = { note = 'name', key = 'from' },
        },
    },
}

-- The Upgrade Tab. Typed a level, each currency's cost from the bot's formulas;
-- the bonus is the game's } filled from the bot's curve, so the level box
-- computes it, with the bonus at its max level.
layout.upgrades = {
    caption = 'Upgrades',
    max_level = 'max',
    columns = {
        { kind = 'amount', head = 'Level<br/>Unlocked', id = 'level', field = 'unlock' },
        {
            kind = 'picture',
            head = 'Upgrade',
            id = 'name',
            field = 'picture',
            after = ' ',
            size = 48,
            ['then'] = { { kind = 'plain', field = 'name' } },
        },
        { kind = 'amount', head = 'Max Level', id = 'max', field = 'max' },
        {
            kind = 'costs',
            head = 'Total Upgrade Costs',
            id = 'costs',
            formula = { field = 'dna_formula' },
            max = { field = 'max' },
            unit = 'x Dead DNA',
            today = {
                kind = 'amount',
                field = 'dna',
                after = 'x [[File:PetDeadCell.png|32px|link=]] Dead DNA',
                ['then'] = {
                    {
                        kind = 'amount',
                        field = 'meal_cost',
                        before = '<br/>',
                        after = 'x ',
                        ['then'] = {
                            {
                                kind = 'template',
                                id = 'icons',
                                noted = {
                                    note = 'name',
                                    table = 'meals',
                                    key = 'meal',
                                    page = 'Data:Cooking Notes',
                                    args = '|32|Cooking#Meals',
                                },
                                template = 'Icons',
                                args = { '{meal}', '32', 'Cooking#Meals' },
                                named = { text = '{meal}' },
                            },
                        },
                    },
                },
            },
            ['then'] = {
                {
                    kind = 'costs',
                    formula = { field = 'meal_formula' },
                    max = { field = 'max' },
                    unit = { field = 'meal_unit' },
                },
            },
        },
        {
            kind = 'text',
            head = 'Description',
            id = 'description',
            field = 'description',
            ['then'] = {
                {
                    kind = 'choose',
                    before = "<br/>'''(",
                    after = ') Max: ',
                    by = { field = 'bonus_kind' },
                    kinds = {
                        curve = {
                            kind = 'text',
                            field = 'effect',
                            fill = { ['}'] = { kind = 'perLevel', field = 'curve' } },
                        },
                        plain = { kind = 'plain', field = 'effect' },
                    },
                    ['then'] = { { kind = 'amount', field = 'at_max', after = "'''" } },
                },
                {
                    kind = 'costs',
                    formula = { field = 'bonus_formula' },
                    lines = { { 'Bonus', 'next' } },
                    unit = { field = 'bonus_unit' },
                },
                {
                    kind = 'amount',
                    field = 'achievement_times',
                    before = "<br/>''",
                    after = { field = 'achievement_after' },
                    ['then'] = { { kind = 'amount', field = 'achievement_max', after = "''" } },
                },
                { kind = 'plain', field = 'minehead_line' },
            },
        },
    },
}

local p = T.subject('Breeding', layout)
local drawCrucible = p.crucible

-- The Crucible Mode's bonuses, under a line naming the Menagerie unlock that opens the mode.
function p.crucible(frame)
    local values = T.values('Breeding', 'crucible')
    local intro = ''
    if values.unlock_text then
        intro = "The Crucible Mode is the Arena's harder second mode, with a bonus set of its own. It is opened by the " ..
            "[[Luminous Menagerie#Unlocks|Luminous Menagerie]] unlock ''" .. values.unlock_text .. "'' (Lumi Rank " ..
            string.format('%d', values.unlock_rank) .. '). ' ..
            (values.unlock_details and ("''" .. values.unlock_details .. "''") or '') .. '\n\n'
    end
    return intro .. drawCrucible(frame)
end

return p