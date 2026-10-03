# Bonus text against the per-level standard

Measured 2026-10-03 on the live wiki by `.claude/scratch/bonus_sweep.py` (read-only;
about 2,800 articles rendered: every article that reads a bot data page or has a
hand-written table). The standard is decisions 296, 483, 497 (W6, W13) and 564
(W22): a game fill-in marker is drawn `{N per level}` where the value per level
is known, a written formula (`{1 + 0.25 per level}x`) where it is not linear,
`X` only where the value is filled from a save, and a diminishing bonus's range.

Filtered out as conforming or not bonus text: the data notice's template names
(`{{ Outdated }}`), formula fills, USD prices, and the formulas The Tome, Giant
Monsters, Royal Guardian, Breeding and Orion write out.

## Raw game markers on show (always a defect)

| Page | Example |
| --- | --- |
| Alchemy/High-IQ Cauldron | `ls give + % more skilling Power than normal: $ Lv. Sentient Cereal x Or Atom` |
| Alchemy/Kazam Cauldron | `world 6, across all characters! Total bonus: $ Essence Boost Ladybug Trench` |
| Alchemy/Power Cauldron | `ls give + % more skilling Power than normal: $ Lv. Platinum Ore x Or Atoms x` |
| Alchemy/Quicc Cauldron | `ls give + % more skilling Power than normal: $ Lv. Slime Sludge x Or Atoms x` |
| Drop Rate | `00/14645000000 1 in 20 5% Domeo Magmus Card +{% Total Drop Rate (Passive) 1.5` |
| Dungeon Loot Dice | `Rank 10{ to get Tier 2 Keychains, and R` |
| Farming/Market | `0 of Cost From Previous lvl: x OG FERTILIZER }x higher chance for Overgrowth` |
| Secrets | `below are the purchasable upgrades. Advice 4 $ Advice on Life and Death Well` |

## `X` / `x` placeholders (review: `X` only where a save fills the value)

| Page | Count | Example |
| --- | ---: | --- |
| Sushi Station | 102 | `it source ] Fish Eggs Tier 1 Knowledge Bonus +X% more Bucks generated Base Value /` |
| Alchemy/Power Cauldron | 30 | `ription Roid Ragin Copper Ore Water Droplets +x Total STR for all players, always.` |
| Alchemy/High-IQ Cauldron | 29 | `iption Stable Jenius Oak Logs Water Droplets +x Total WIS for all players, always.` |
| Alchemy/Quicc Cauldron | 27 | `ion Swift Steppin Pocket Sand Water Droplets +x Total AGI for all players, always.` |
| Alchemy/Kazam Cauldron | 20 | `scription Lotto Skills Thread Water Droplets +x LUK for all players, always. Dropp` |
| Obols | 16 | `9.09%: -1 ~ +1 9.09%: -1 ~ +1 Str 20%: -1 ~ +X 20%: -1 ~ +X 18.2%: -1 ~ +X 18.2%:` |
| The Beanstalk | 15 | `en Peanut # 1 Increases Mining Efficiency by X%. Butter Bar # 2 Increases your Ba` |
| Guilds | 14 | `Icon Bonus MaxLvl Effect Req Guild Gifts 100 +x% chance for an extra Guild Gift to` |
| Coral Reef | 12 | `ry day you play, your Grind Time bubble gets +X LVs Anemone Coral Max Level 10 Ini` |
| Wind Walker | 12 | `by  % of your normal Drop Rate. Total Bonus: +X% Tempest Drop Rate Cost Moondust B` |
| Minigames | 8 | `edit \| edit source ] Bonus Per Level DMG +1% +x% Damage to Monsters COIN +1% +x% C` |
| Equinox | 7 | `powerful! Unlocks Total Levels: 8/13/23/33/33+x (With Dream Clouds #13, #19, #35,` |
| The Caverns/Sentinel Passages | 5 | `st 10 Cost Scaling 1.3 The fountain fills up Xx faster while you are actively sta` |
| The Caverns/Shallow Caverns | 5 | `core +0.08x Max Level 20 All hounds now heal X% HP every 3s Bigger Bow Wow Score` |
| Drop Rate | 4 | `Alchemy [ edit \| edit source ] Droppin Loads +x% Drop Rate. Thanks to this upgrade` |
| Coins | 3 | `Golden Food) Boosts coins dropped by mobs by x%. Golden foods are never consumed.` |
| Construction | 3 | `er (Active) 3rd Salt Lick Bonus Construction +x% Refinery speed for all cycle type` |
| Jelly | 3 | `17 First Cost 13.7 Cost ×/LV 1.1 You now get +X Bloodcells every 1 DMG dealt! This` |
| Mr Minehead's Depth Charge | 3 | `if you're online! Current Research AFK rate: X%. Introduction Your second opponen` |
| 3D Printer | 2 | `ruction Samples taken for the 3d printer are +x% bigger! Arcade's Golden Ball Bonu` |
| Breeding | 2 | `of the Paw Beast Master Boosts Pet Power by x%. Pet Power increases Pet Damage.` |
| Divinity | 2 | `en Children talent - +% damage Jade Emporium - x higher Blessing bonus Coral Kid -` |
| Giant Monsters | 2 | `Alchemy Bubble Killing a Giant Monster has a x% chance to not decrease the Giant` |
| Legend Talents | 2 | `d so on. Spend these on Talents to give them +X LV! Super Duper Talents MaxLV 5 Su` |
| The Caverns/Kaipu | 2 | `ethod bonuses are 1.10x higher! Total bonus: Xx 9 RNG Oxidizing Layer 283 K Cobal` |
| Alchemy | 1 | `ss (Active) 6th Salt Lick Bonus Construction +x% Liquid rate and Capacity for all` |
| Arcane Cultist | 1 | `Max level 10 The max Arcane Crystal bonus is + x higher` |
| Research | 1 | `an observation, all adjacent lenses will be X% more powerful! As more upgrades a` |
| The Caverns/Glowshroom Tunnels | 1 | `note you're tuned to! x Harp Note Gain Has a X% chance of finding an opal! This d` |
| Worship | 1 | `wer Defense Salt Lick (Bonus 7) Construction x% Points Earned during Worship Towe` |
