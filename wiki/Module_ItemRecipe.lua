-- Reads the recipe data IdleonWikiBot publishes and puts it into Cargo.
--
-- The data lives at Module:ItemRecipe/data.json and is written by the bot from
-- the game's own files. Do not edit that page: the next run replaces it. This
-- module is safe to edit -- it is presentation and glue.
--
-- One data page, two tables: the headers and the steps are one subject and a
-- module may fill any number of tables from the page it reads.
--
-- p.store  emits {{ItemRecipeStore}} per recipe and {{ItemRecipeStepStore}}
--          per step. Data:ItemRecipe calls this.
-- p.count  how many recipes and steps the data holds.

local data = mw.loadJsonData('Module:ItemRecipe/data.json')
local p = {}

local function value(one)
    if one == nil then return '' end
    return tostring(one)
end

local RECIPE_FIELDS = { 'item', 'levelRequired', 'expGiven', 'craftNumber', 'tab' }
local STEP_FIELDS = { 'recipe', 'ordering', 'indent', 'item', 'quantity' }

local function calls(rows, template, fields, out)
    for _, one in ipairs(rows) do
        local call = { '{{' .. template }
        for _, field in ipairs(fields) do
            call[#call + 1] = '|' .. field .. '='
            call[#call + 1] = value(one[field])
        end
        call[#call + 1] = '}}'
        out[#out + 1] = table.concat(call)
    end
end

-- 410 headers and 3,404 steps at five fields each. The preprocessor's limit is
-- about 3,000 rows at eleven fields and scales with the field count, so these
-- fit one page together with room to spare.
function p.store(frame)
    local out = {}
    calls(data.recipes, 'ItemRecipeStore', RECIPE_FIELDS, out)
    calls(data.steps, 'ItemRecipeStepStore', STEP_FIELDS, out)
    -- preprocess, or the calls are returned as text and nothing is ever stored.
    return frame:preprocess(table.concat(out, '\n'))
end

-- `#data.recipes` is 0, not 410. mw.loadJsonData hands back a read-only proxy
-- table and the length operator is not implemented on it -- `ipairs` walks it
-- correctly, so the two disagree and only the count is wrong.
function p.count()
    local recipes, steps = 0, 0
    for _ in ipairs(data.recipes) do recipes = recipes + 1 end
    for _ in ipairs(data.steps) do steps = steps + 1 end
    return recipes .. ' recipes, ' .. steps .. ' steps'
end

return p
