        local need = (#ranks > 1 and '\n' or '') .. table.concat(lines, '\n')
        -- The last picture's cell holds a box for any rank past it, from the
        -- game's rule (the bot's formula on the rank the screen shows, L).
        if picture == last and data.shellRankFormula then
            local before = data.shellRankFormula:gsub('%f[%w]L%f[%W]', '(L - 1)')
            need = need .. '\n' .. T.atLevel({ name = 'shellRank', label = 'Rank', min = final + 1, outputs = {
                { label = 'Total', formula = data.shellRankFormula, format = 'full' },
                { label = 'To Rank Up', formula = data.shellRankFormula .. ' - ' .. before, format = 'full' } } })
        end
        rows[#rows + 1] = { key = string.format('%d', picture), cells = {
            rank = '[[File:Elegant Seashell Tier ' .. string.format('%d', picture + 1) .. ".png|link=]]<br>'''" .. label .. "'''",
            need = need,
        } }
