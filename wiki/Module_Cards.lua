local T = require('Module:GameTable')

local p = {}

-- How often a card drops: a box for each term of the card drop multiplier (the Card Stamp among
-- them), the card's chance, the Drop Rate and each skill's AFK rates, and the chances and AFK hours
-- worked out from them, each formula the bot's from the game's rules (the data page's cardDrop).
function p.cardDrop(frame)
    local one = T.values('Cards', 'values').cardDrop[1]
    return T.calculator({ name = 'cardDrop', inputs = one.inputs, outputs = one.outputs, frame = frame })
end

return p
