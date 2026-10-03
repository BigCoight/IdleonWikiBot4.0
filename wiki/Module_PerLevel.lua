-- Writes a per-level fill: the notation every generated table uses where the
-- game puts a number that grows with a level.
--
-- The bot publishes each fill as its curve, never as text, so this module and
-- the Calculator gadget read the same fields:
--   { kind = 'add', per = 20 }                       {20 per level}
--   { kind = 'add', per = 2.5, base = 25 }           {25 + 2.5 per level}
--   { kind = 'decay', x1 = 40, x2 = 70 }             {40 × level ÷ (70 + level)}
--   { kind = 'decayMulti', x1 = 2.4, x2 = 70 }       {1 + 2.4 × level ÷ (70 + level)}
--   { kind = 'double', per = 3, every = 50 }         {3 × level × 2^⌊level ÷ 50⌋}
--   { kind = 'ceil', every = 4 }                     {⌈level ÷ 4⌉}
--   { kind = 'cheaper', per = 1 }                    {100 × (1 − 1 ÷ (1 + 1 × level ÷ 100))}
-- `addDecay` writes as `add` (the game's addDECAY is linear to level 50,000).
-- `counter` names what the value grows with where it is not the level
-- (`tier`, `rarity`), and `offset` is added to it first (`ceil` only).
--
-- Which of the game's marks a fill stands for is chosen where it is written,
-- not in the curve: one curve can fill `{` (form 'value'), `}` (form 'multi',
-- 1 + value/100, written {1 + 0.01 per level}) and a value rounded up
-- (form 'up', {⌈...⌉}).
--
-- A multiplier is written without its x: the game's own text carries it after
-- the mark (}x higher Fuel Capacity, {x Worship Charge), so a fill reads
-- {1 + 0.01 per level}x; one that wrote its own would read xx. A multiplier
-- drawn with no game text around it adds its own x.
--
-- The bot's own copy of these rules is `shared.curve_text` in
-- idleonwikibot/core/wiki/subjects/shared.py; a shape is added to both, and
-- to the gadget, or to none.
--
-- p.text(curve, form)   the notation, form defaulting to 'value'
-- p.perLevel(per, base) {per per level}, or {base + per per level}

local p = {}

-- A number as a fill writes it: up to ten significant figures, so an exact
-- coefficient is written in full; one with more than six is a repeating
-- fraction of the game's arithmetic and is cut to four, never below its whole
-- digits.
local function figure(value)
    local text = string.format('%.10g', value)
    local mantissa = text:gsub('e.*$', ''):gsub('[-.]', ''):gsub('^0+', '')
    if #mantissa <= 6 then return text end
    local whole = math.abs(value) >= 1 and #string.format('%d', math.floor(math.abs(value))) or 0
    return string.format('%.' .. math.max(4, whole) .. 'g', value)
end

-- The curve's value as an expression, its coefficients times `scale`.
local function expression(curve, scale)
    local kind, counter = curve.kind, curve.counter or 'level'
    if kind == 'add' or kind == 'addDecay' then
        local per, base = curve.per * scale, (curve.base or 0) * scale
        if base ~= 0 then return figure(base) .. ' + ' .. figure(per) .. ' per ' .. counter end
        return figure(per) .. ' per ' .. counter
    elseif kind == 'decay' or kind == 'decayMulti' then
        return figure(curve.x1 * scale) .. ' × ' .. counter .. ' ÷ (' .. figure(curve.x2) .. ' + ' .. counter .. ')'
    elseif kind == 'double' then
        return figure(curve.per * scale) .. ' × ' .. counter .. ' × 2^⌊' .. counter .. ' ÷ ' .. figure(curve.every) .. '⌋'
    elseif kind == 'cheaper' then
        return '100 × (1 − 1 ÷ (1 + ' .. figure(curve.per * scale) .. ' × ' .. counter .. ' ÷ 100))'
    elseif kind == 'ceil' then
        local inner = counter
        if (curve.offset or 0) ~= 0 then inner = '(' .. counter .. ' + ' .. figure(curve.offset) .. ')' end
        local steps = '⌈' .. inner .. ' ÷ ' .. figure(curve.every) .. '⌉'
        local per = (curve.per or 1) * scale
        if per == 1 then return steps end
        return figure(per) .. ' × ' .. steps
    end
    error('Module:PerLevel: no per-level curve "' .. tostring(kind) .. '"')
end

function p.text(curve, form)
    form = form or 'value'
    if curve.kind == 'decayMulti' or form == 'multi' then
        return '{1 + ' .. expression(curve, curve.kind == 'decayMulti' and 1 or 0.01) .. '}'
    elseif form == 'up' then
        return '{⌈' .. expression(curve, 1) .. '⌉}'
    elseif form == 'value' then
        return '{' .. expression(curve, 1) .. '}'
    end
    error('Module:PerLevel: no fill form "' .. tostring(form) .. '"')
end

function p.perLevel(per, base)
    return p.text({ kind = 'add', per = per, base = base })
end

return p
