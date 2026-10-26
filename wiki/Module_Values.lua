-- The argument and number helpers the wiki's modules share: a value as text,
-- an argument that may be empty, an empty cell, and a number written out.
-- Module:GameTable re-exports them as T.asText, T.given, T.blank, T.figure and
-- T.commas.

local p = {}

--- A value as text: nil is empty.
function p.asText(one)
    if one == nil then return '' end
    return tostring(one)
end

--- An argument or field that may be empty: nil for nil and for a blank string,
--- the trimmed string otherwise. Another type comes back as it is.
function p.given(value)
    if value == nil then return nil end
    if type(value) == 'string' then
        value = mw.text.trim(value)
        if value == '' then return nil end
    end
    return value
end

--- Whether a stored field holds nothing: nil, an empty string or '0'.
function p.blank(value)
    return value == nil or value == '' or value == '0'
end

--- A whole number below 1e15 exactly; any other to ten significant figures, written
--- out in full where that form is an exponent: {{Numdisplay}} and {{Chancedisplay}} refuse `2e-09`. nil is empty.
function p.figure(value)
    if value == nil then return '' end
    if value == math.floor(value) and math.abs(value) < 1e15 then return string.format('%d', value) end
    local text = string.format('%.10g', value)
    local sign, whole, fraction, exponent = text:match('^(%-?)(%d+)%.?(%d*)e([-+]%d+)$')
    if not whole then return text end
    local digits = whole .. fraction
    local point = #whole + tonumber(exponent)
    if point <= 0 then
        text = '0.' .. string.rep('0', -point) .. digits
    elseif point >= #digits then
        text = digits .. string.rep('0', point - #digits)
    else
        text = digits:sub(1, point) .. '.' .. digits:sub(point + 1)
    end
    return sign .. text
end

--- A number with a comma between each three digits of its whole part: 261,725.
--- A numeric string is read as the number it holds.
function p.commas(value)
    local text = p.figure(tonumber(value))
    local sign, whole, rest = text:match('^(%-?)(%d+)(.*)$')
    if not whole then return text end
    whole = whole:reverse():gsub('(%d%d%d)', '%1,'):reverse():gsub('^,', '')
    return sign .. whole .. rest
end

return p
