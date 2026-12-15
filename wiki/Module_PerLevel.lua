-- Writes a per-level fill: the notation every generated table uses where the
-- game puts a number that grows with a level.
--
-- The bot publishes each fill as its curve, never as text, so this module and
-- the Calculator gadget read the same fields:
--   { kind = 'add', per = 20 }                       {20 per level}
--   { kind = 'add', per = 2.5, base = 25 }           {25 + 2.5 per level}
--   { kind = 'decay', x1 = 40, x2 = 70 }             {40 × level ÷ (70 + level)}
--   { kind = 'decayMulti', x1 = 2.4, x2 = 70 }       {1 + 2.4 × level ÷ (70 + level)}
--   { kind = 'double', per = 3, every = 50 }         {3 × level × 2^floor(level ÷ 50)}
--   { kind = 'ceil', every = 4 }                     {ceil(level ÷ 4)}
--   { kind = 'cheaper', per = 1 }                    {100 × (1 − 1 ÷ (1 + 1 × level ÷ 100))}
--   { kind = 'power', per = 3 }                      {3^level}
--   { kind = 'power', per = 1.15, base = 619 }       {619 × 1.15^level}
--   { kind = 'intervalAdd', x1 = 1, x2 = 10 }        {1 + 1 per 10 levels}
--   { kind = 'add', per = -2, base = 600 }           {600 − 2 per level}
--   { kind = 'addRising', x1 = 1, x2 = 0.02 }        {1 × level + 0.02 × level × (level + 1) ÷ 2}
-- A curve of kind `formula` is a value no shape here draws (a square root, a capped power):
-- its notation is its formula as a reader follows it, {1 + level^0.5 ÷ 100}, and as a
-- multiplier {1 + (…) ÷ 100}.
-- Any curve may carry `formula`: the value as a calculator formula over `L` and the page's
-- fields, for a value that depends on more than the level. The notation is the curve's own,
-- the value with every field at its least; the gadget computes from the formula.
-- A decay with a base writes it first: {10 + 50 × level ÷ (10 + level)}; one
-- that falls from its base has a negative x1: {100 − 200 × level ÷ (50 + level)}.
-- `addDecay` writes the game's addDECAY whole: per × min(level, 50000) + per × 50000 ×
-- max(level − 50000, 0) ÷ (level + 100000), linear to level 50,000 and slowing after.
-- `counter` names what the value grows with where it is not the level
-- (`tier`, `rarity`), and `offset` is added to it first, for every kind:
-- {20 × (level − 1) ÷ (350 + level − 1)}.
-- `from` is the least counter the value exists at, and `below` the text the fill
-- reads when its row's box holds less (an object below its first depth); the
-- notation does not change.
--
-- Which of the game's marks a fill stands for is chosen where it is written,
-- not in the curve: one curve can fill `{` (form 'value'), `}` (form 'multi',
-- 1 + value/100, written {1 + 0.01 per level}) and a value rounded up
-- (form 'up', {ceil(...)}). A curve whose `round` is 'down' is one the game
-- floors: its value is written {floor(...)} and computes rounded down. One whose
-- `round` is 'nearest' the game rounds to the nearest whole number: written
-- {round(...)}, it computes as JavaScript's Math.round.
--
-- A multiplier is written without its x: the game's own text carries it after
-- the mark (}x higher Fuel Capacity, {x Worship Charge), so a fill reads
-- {1 + 0.01 per level}x; one that wrote its own would read xx. A multiplier
-- drawn with no game text around it adds its own x.
--
-- `p.text` wraps the notation in a span carrying the curve as data- attributes
-- (class gt-per), which the GameCalculator gadget turns into the fill's value,
-- read from its row's level box or from a box of its own outside a table, and
-- adds the gadget's category, which is what loads it on the page.
-- `p.plain` is the bare notation, for a place a span cannot go: an HTML
-- attribute, a link label, a template argument that is itself markup.
--
-- The bot's own copy of these rules is `shared.curve_text` in
-- idleonwikibot/core/wiki/subjects/shared.py (the mirror of `p.plain`); a shape
-- is added to both, and to the gadget (MediaWiki:Gadget-Calculator.js), or to
-- none.
--
-- p.text(curve, form)   the notation in its span, form defaulting to 'value'
-- p.plain(curve, form)  the notation alone
-- p.perLevel(per, base) {per per level}, or {base + per per level}, in its span
-- p.fill(frame)         p.text from a template's arguments: the curve's fields, and `form`:
--                       {{#invoke:PerLevel|fill|kind=power|per=1.15|base=619|offset=-12|counter=depth}}

local p = {}

-- A number as a fill writes it: up to ten significant figures, so an exact
-- coefficient is written in full; one with more than six is a repeating
-- fraction of the game's arithmetic and is cut to four, never below its whole
-- digits. One written with an exponent (2.167e+37) is cut to four.
local function figure(value)
    local text = string.format('%.10g', value)
    local mantissa = text:gsub('e.*$', ''):gsub('[-.]', ''):gsub('^0+', '')
    if #mantissa <= 6 then return text end
    if text:find('e', 1, true) then return string.format('%.4g', value) end
    local whole = math.abs(value) >= 1 and #string.format('%d', math.floor(math.abs(value))) or 0
    return string.format('%.' .. math.max(4, whole) .. 'g', value)
end

-- A counter's plural: levels, wishes.
local function plural(word)
    for _, ending in ipairs({ 's', 'sh', 'ch', 'x' }) do
        if word:sub(-#ending) == ending then return word .. 'es' end
    end
    return word .. 's'
end

-- The counter as a factor ((level − 1)) and as a term of a sum (level − 1):
-- the level, or the curve's own counter, plus its offset.
local function counters(curve)
    local counter, offset = curve.counter or 'level', curve.offset or 0
    if offset == 0 then return counter, counter end
    local term = counter .. (offset < 0 and ' − ' or ' + ') .. figure(math.abs(offset))
    return '(' .. term .. ')', term
end

-- The curve's value as an expression, its coefficients times `scale`; `lead`
-- is added to a constant part where the curve has one (a multiplier's 1
-- folded into intervalAdd's x1).
-- A formula in the gadget's language as a reader follows it: pow(a, b) of two plain terms
-- is a^b (each in brackets where it is a sum), *, / and - are ×, ÷ and −, jsround is round and L the counter (curves.readable).
local function readable(formula, counter)
    local function term(one) return one:find(' ') and ('(' .. one .. ')') or one end
    local text = formula:gsub('pow%(([^(),]+), ([^(),]+)%)', function(base, power)
        return term(base) .. '^' .. term(power)
    end)
    text = text:gsub(' %* ', ' × '):gsub(' / ', ' ÷ '):gsub(' %- ', ' − '):gsub('jsround%(', 'round(')
    return (text:gsub('%f[%w_]L%f[^%w_]', counter))
end

local function expression(curve, scale, lead)
    local kind = curve.kind
    local counter, term = counters(curve)
    if kind == 'formula' then
        return readable(curve.formula, counter)
    elseif kind == 'intervalAdd' then
        local start = (lead or 0) + curve.x1 * scale
        local head = start ~= 0 and (figure(start) .. ' + ') or ''
        if (curve.offset or 0) ~= 0 then
            local steps = 'floor(' .. counter .. ' ÷ ' .. figure(curve.x2) .. ')'
            return head .. (scale ~= 1 and (figure(scale) .. ' × ' .. steps) or steps)
        end
        return head .. figure(scale) .. ' per ' .. figure(curve.x2) .. ' ' .. plural(curve.counter or 'level')
    elseif kind == 'addDecay' then
        local per, base = curve.per * scale, (curve.base or 0) * scale
        local knee, below = figure(50000), figure(100000)
        local linear = (per == 1 and '' or (figure(per) .. ' × ')) .. 'min(' .. counter .. ', ' .. knee .. ')'
        local text = linear .. ' + ' .. figure(per * 50000) .. ' × max(' .. counter .. ' − ' .. knee .. ', 0) ÷ ('
            .. counter .. ' + ' .. below .. ')'
        return base ~= 0 and (figure(base) .. ' + ' .. text) or text
    elseif kind == 'add' then
        local per, base = curve.per * scale, (curve.base or 0) * scale
        -- A falling value (the game's reduce) reads 600 − 2 per level.
        if base ~= 0 then
            return figure(base) .. (per < 0 and ' − ' or ' + ') .. figure(math.abs(per)) .. ' per ' .. counter
        end
        return (per < 0 and '−' or '') .. figure(math.abs(per)) .. ' per ' .. counter
    elseif kind == 'addRising' then
        -- The game's add with an x2: x1 a level, and x2 more each level after.
        return figure(curve.x1 * scale) .. ' × ' .. counter .. ' + ' .. figure(curve.x2 * scale) .. ' × ' ..
            counter .. ' × (' .. term .. ' + 1) ÷ 2'
    elseif kind == 'decay' or kind == 'decayMulti' then
        local x1, base = curve.x1 * scale, (curve.base or 0) * scale
        local decay = figure(math.abs(x1)) .. ' × ' .. counter .. ' ÷ (' .. figure(curve.x2) .. ' + ' .. term .. ')'
        if base ~= 0 then return figure(base) .. (x1 < 0 and ' − ' or ' + ') .. decay end
        return (x1 < 0 and '−' or '') .. decay
    elseif kind == 'power' then
        local power, base = figure(curve.per) .. '^' .. counter, (curve.base or 0) * scale
        if base == 0 then return power end
        return figure(base) .. ' × ' .. power
    elseif kind == 'charm' then
        -- A Sneaking charm's stat: a decay capped at x2, and a slower one past it.
        local x1, x2 = figure(curve.x1 * scale), figure(curve.x2 * scale)
        return 'min(' .. x1 .. ' + ' .. x2 .. ' × ' .. counter .. ' ÷ (50 + ' .. term .. '), ' .. x2 .. ') + ' ..
            x2 .. ' × ' .. counter .. ' ÷ (900 + ' .. term .. ')'
    elseif kind == 'double' then
        return figure(curve.per * scale) .. ' × ' .. counter .. ' × 2^floor(' .. counter .. ' ÷ ' .. figure(curve.every) .. ')'
    elseif kind == 'cheaper' then
        return '100 × (1 − 1 ÷ (1 + ' .. figure(curve.per * scale) .. ' × ' .. counter .. ' ÷ 100))'
    elseif kind == 'ceil' then
        local steps = 'ceil(' .. counter .. ' ÷ ' .. figure(curve.every) .. ')'
        local per = (curve.per or 1) * scale
        if per == 1 then return steps end
        return figure(per) .. ' × ' .. steps
    end
    error('Module:PerLevel: no per-level curve "' .. tostring(kind) .. '"')
end

function p.plain(curve, form)
    form = form or 'value'
    if curve.kind == 'formula' and form == 'multi' then
        return '{1 + (' .. expression(curve, 1) .. ') ÷ 100}'
    elseif curve.kind == 'intervalAdd' and form == 'multi' then
        return '{' .. expression(curve, 0.01, 1) .. '}'
    elseif curve.kind == 'decayMulti' or form == 'multi' then
        return '{1 + ' .. expression(curve, curve.kind == 'decayMulti' and 1 or 0.01) .. '}'
    elseif form == 'up' then
        return '{ceil(' .. expression(curve, 1) .. ')}'
    elseif form == 'value' and curve.round == 'down' then
        return '{floor(' .. expression(curve, 1) .. ')}'
    elseif form == 'value' and curve.round == 'nearest' then
        return '{round(' .. expression(curve, 1) .. ')}'
    elseif form == 'value' then
        return '{' .. expression(curve, 1) .. '}'
    end
    error('Module:PerLevel: no fill form "' .. tostring(form) .. '"')
end

-- The curve's fields as the span's data- attributes, in a fixed order; a number
-- to 15 significant figures, so the gadget computes from the game's value.
local FIELDS = { 'kind', 'per', 'base', 'x1', 'x2', 'every', 'offset', 'counter', 'formula', 'from', 'below' }

function p.text(curve, form)
    local notation = p.plain(curve, form)
    local attrs = {}
    for _, key in ipairs(FIELDS) do
        local value = curve[key]
        -- A formula curve's multiplier computes as one: the gadget works `formula` as it is.
        if key == 'formula' and value ~= nil and curve.kind == 'formula' and form == 'multi' then
            value = '1 + (' .. value .. ') / 100'
        end
        if value ~= nil then
            if type(value) == 'number' then value = string.format('%.15g', value) end
            attrs[#attrs + 1] = 'data-' .. key .. '="' .. mw.text.encode(tostring(value)) .. '"'
        end
    end
    if form and form ~= 'value' then attrs[#attrs + 1] = 'data-form="' .. form .. '"' end
    -- A curve the game floors computes rounded down.
    if (form or 'value') == 'value' and curve.round == 'down' then attrs[#attrs + 1] = 'data-form="down"' end
    -- A curve the game rounds to the nearest whole number computes so.
    if (form or 'value') == 'value' and curve.round == 'nearest' then attrs[#attrs + 1] = 'data-form="nearest"' end
    return '<span class="gt-per" ' .. table.concat(attrs, ' ') .. '>' .. notation .. '</span>'
        -- The GameCalculator gadget loads only on pages in its category.
        .. '[[Category:Pages using gadget GameCalculator]]'
end

function p.perLevel(per, base)
    return p.text({ kind = 'add', per = per, base = base })
end

-- The fields a template passes as numbers; an empty argument is no field.
local NUMBERS = { per = true, base = true, x1 = true, x2 = true, every = true, offset = true, from = true }

function p.fill(frame)
    local curve, form = {}, nil
    for key, value in pairs(frame.args) do
        value = mw.text.trim(value)
        if value ~= '' then
            if key == 'form' then
                form = value
            elseif NUMBERS[key] then
                curve[key] = tonumber(value) or error('Module:PerLevel: ' .. key .. ' is no number: "' .. value .. '"')
            else
                curve[key] = value
            end
        end
    end
    return p.text(curve, form)
end

return p