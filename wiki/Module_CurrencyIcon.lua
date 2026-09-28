-- Draws a currency picture -- beside a price, a cost or a requirement -- at its
-- own size, no wider than a cap. This module is safe to edit.
--
-- The cap is CSS max-width, set by Template:CurrencyIcon/styles.css. A size in
-- the file link itself would be a fixed width, and MediaWiki scales a smaller
-- picture up to it.
--
-- p.icon(file, options)  for other modules: options.text (drawn beside the
--                        picture), options.link, options.max (16, 24 or 32;
--                        24 when left out), options.extension ('png').
-- p.styles()             the stylesheet, once for a whole table of icons. After
--                        a wikitext table, on a new line: before it, the `{|`
--                        no longer starts a line and the table is not drawn.
-- p.main(frame)          for Template:CurrencyIcon: 1=file, text=, link=,
--                        max=, ext=. It loads the stylesheet itself.

local p = {}

local STYLES = 'Template:CurrencyIcon/styles.css'

-- The caps the stylesheet has a class for. Another is one more class there
-- and one more line here.
local CLASSES = {
    [16] = 'currency-icon currency-icon-16',
    [24] = 'currency-icon',
    [32] = 'currency-icon currency-icon-32',
}

function p.styles()
    return mw.getCurrentFrame():extensionTag('templatestyles', '', { src = STYLES })
end

function p.icon(file, options)
    options = options or {}
    local class = CLASSES[tonumber(options.max) or 24] or CLASSES[24]
    local link = options.link or ''
    local out = '<span class="' .. class .. '">[[File:' .. file .. '.' .. (options.extension or 'png')
        .. '|link=' .. link .. ']]</span>'
    local text = options.text
    if text and text ~= '' then
        if link ~= '' then text = '[[' .. link .. '|' .. text .. ']]' end
        out = out .. '&nbsp;' .. text
    end
    return out
end

function p.main(frame)
    local args = frame:getParent().args
    local file = mw.text.trim(args[1] or '')
    if file == '' then return '' end
    return p.styles() .. p.icon(file, {
        text = args.text,
        link = args.link,
        max = args.max,
        extension = args.ext,
    })
end

return p
