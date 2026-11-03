# Cape Vine and the Pet Mart's free gems (maintainer, 2026-11-03)

## Cape Vine

- **Page**: a new page, `Cape Vine` (Title Case). Neither `Cape Vine` nor `Hat Rack` exists on the wiki.
- **Rows**: one per cape the vine takes: picture, name, the six stats and the bonus slots as the item holds them, with a calculator (capes deposited, companion owned, golden vine or not) scaling every row.
- **Measured (1.25)**: the vine opens with the World 3 town's portal (`KillsLeft2Advance[100][0] <= 0`); the server's chat line places it at the NPC Catherine in World 4. Each deposited cape gives `Weapon_Power, STR, AGI, WIS, LUK, Defence` and both `UQ` slots times `1 + (capes deposited + Companions(105)) / 100`, a quarter of that off a golden vine. Golden vines: `1 + OptionsListAccount[669] + 3 * (bundle ban_o)`; the next costs class level `1000 + 500 * bought`. 24 capes qualify; `EquipmentCape1` is never deposited on its own from the found list.
- **Stats kept from the last cape** (maintainer, 2026-11-03): the capes table shows each cape's stats as the item gives them; the rules carry a generated note (`lastOnlyNote`) while the code sets each stat from another total (`PremHatBonTOT`) rather than adding into the vine's own (`CapeVineBonTOT`). The fact reads both totals, so the note leaves when the code adds.
- **Bonus index** (maintainer, 2026-11-03): publish both shapes from the repository: `bonus1_*`/`bonus2_*` for the page's formula cells, and `bonuses` (slot text, words, value) for the index. `calcEtcBonuses` adds every `CapeVineBonTOT` key into `TotalStatsETCmap`, so the `EtcBonuses` source matches the slot text as an item's misc text does.

## Pet Mart free gems

- **Backfill**: every shop day from day 1, computed at the current `GemPM_x`, with the Pacific Time date the day starts on beside it (the maintainer: day 255 is October 30). A day's multiplier can be set by hand (`overrides/tables/pet_mart_gem_multipliers.toml`) for past events; a recorded day uses its recorded `GemPM_x`, and a hand period that disagrees with a record is refused.
- **Checked**: the maintainer's account was offered 50 gems on shop day 257 and 12 on day 258; the rule run with the build's generator gives the same, and those two days are the only consecutive pair giving 50 then 12.
