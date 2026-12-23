local T = require('Module:GameTable')

local layout = {}

-- One set's tiers: {{#invoke:Cards|set_tiers|set=Extreme Resources}}.
layout.set_tiers = {
    caption = '{set} Set Tiers',
    form = 'table',
    footer = '{skillsNote}',
    footer_form = 'small',
    columns = {
        { kind = 'picture', head = 'Set tier', id = 'tier', field = 'star_file', size = 36, link = false },
        { kind = 'text', head = 'Bonus of the equipped set', id = 'bonus', field = 'bonus', before = '+',
            fill = { ['{'] = { kind = 'plain', field = 'amount' } } },
        { kind = 'number', head = 'Card levels needed, whole set', id = 'needed', field = 'levelsNeeded',
            format = '%d' },
    },
}

local p = T.subject('Cards', layout)

-- How often a card drops: a box for each term of the card drop multiplier (the Card Stamp among
-- them), the card's chance, the Drop Rate and each skill's AFK rates, and the chances and AFK hours
-- worked out from them, each formula the bot's from the game's rules (the data page's cardDrop).
function p.cardDrop(frame)
    local one = T.values('Cards', 'values').cardDrop[1]
    return T.calculator({ name = 'cardDrop', inputs = one.inputs, outputs = one.outputs, frame = frame })
end

return p
