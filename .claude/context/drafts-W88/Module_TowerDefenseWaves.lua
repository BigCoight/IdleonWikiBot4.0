local p = {}

local function explode(list, delimiter)
    if delimiter == nil then
		delimiter = "%s"
	end
	t = {}
	for str in string.gmatch(list, "([^" .. delimiter .. "]+)") do
		table.insert(t, tonumber(str))
	end
	return t
end

function p.generateWaves(frame)
	local tabs, name, ret = {}, '1-30', '{{TDwaves/head|Waves}}'
	local countList = explode(frame.args.MonsterCount, ",")
	local skull = explode(frame.args.Skull, ",")
	local size = explode(frame.args.Size, ",")
	local color = explode(frame.args.Type, ",")
	local waves = tonumber(frame.args.MaxWave)
	local baseHP = tonumber(frame.args.BaseHealth)
	local sizeText = {"Zoomo", "Normo", "Largo", "Gigao"}
	local colorText = {"Grey", "Red", "Blue", "Green", "Yellow", "Purple"}
	
	-- For the formula (or the main part of it) it is floating around there so search for ` _customBlock_2inputs("WorshipMobHpMulti" ` to find the general area within _customEvent_WorshipStuff.
	for i = 1, waves do
		local wavePos
		if((i % 30) > 0) then wavePos = i % 30 end
		if((i % 30) == 0) then wavePos = 30 end -- We want to keep 30 instead of getting 0.
		local multi = math.floor((i-1) / 30) -- "waveAdjustmentTIER" : Increase value every 30 waves. Floor(Max((Wave-1)-(len(countList)-30))/30) is the equivalent formula in game. Yes, a good portion of that is pointless for now since the list is always a lenght of 30. This is for future proofing if Lava decides to do something dumb.
		local waveSkull = skull[wavePos] + (2 * multi) -- 17 skull types. Modular based on wave count.
		local enemyNum = math.ceil(countList[wavePos] * (1 + multi / 3)) -- Increases every 30 waves.
		local health = math.ceil(baseHP * (3 ^ (size[wavePos] - 2)) * ((3 + 0.3 * waveSkull)^waveSkull)) -- Increases by Skull level.
		-- Ceil(BaseHP * (3 ^ (size - 2)) * ((3 + 0.3 * skull)^skull)) : Combination of part of _customEvent_WorshipStuff and WorshipMobHpMulti
		local sizeW = size[wavePos] -- Enemy size modifier.
		local colorW = color[wavePos] + 1 -- Enemy color/ability modifier.
		if(i > 2 and (wavePos == 1)) then
			tabs[#tabs + 1] = { name = name, body = frame:preprocess(ret .. '\n|}') }
			name, ret = i .. '-' .. (i + 29), '{{TDwaves/head|Waves}}'
		end
		-- {{TDwaves/row|31|3|Skull2|Normo|Grey|52|156}} 
		-- waveSkull has to be limited to the 0 to 16 range as the last skull is an infinite skull, but the image doesn't change.
		ret = ret .. "{{TDwaves/row|" .. i .. "|" .. enemyNum .. "|Skull" .. math.min(waveSkull, 16) .. "|" .. sizeText[sizeW] .. 
			"|" .. colorText[colorW] .. "|{{Numdisplay|" .. health .. "}}|{{Numdisplay|" .. (health * enemyNum) .. "}}}}";
	end
	tabs[#tabs + 1] = { name = name, body = frame:preprocess(ret .. '\n|}') }
	return require('Module:GameTable').tabs(frame, { tabs = tabs })
end
	
return p