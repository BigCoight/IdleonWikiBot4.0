# The Slab, item wiki names, the Upgrade Vault, Glimbo, and bonus-source tables (W95)

Issue #8's eight items. Answers of the maintainer, 2026-10-23, on rows measured on 1.24
and the live wiki.

## Measured before deciding

- **Tome Immortal Nametag** is not in 1.24's Slab (`SlabItemOrderRepo`), and live Cargo
  holds it with `SlabOrder` empty (`Data:Item 3`): the Slab page already leaves it out.
  No capture is needed for it unless a Steam build newer than 1.24 exists.
- **The Slab holds 1,935 items** on 1.24 and in live Cargo; `The Slab` types its tab labels
  (`1501–1927`).
- **Item names**: of every data page built on 1.24, only `Module:Bonuses/data.json` names
  `EquipmentHats145` by its game name (`Witch Hat (Stats, EquipmentHats145)`,
  `Witch Hat (Class EXP)`, both `item: Witch Hat`). `Module:Events/data.json` (the
  Halloween Treat box), ItemSource, Enemy and Item already carry `Witch Hat (Halloween 2026)`
  and `Halloween Pumpkin (Hat)`. No article names the affected bonus keys.
- **`Summoning.VaultUpgMaxLV`** (1.24): Gilded Awnings (event shop 65) adds 25 to the 54
  upgrades of `Research[63]`, alone. Glimbo trades reach the 22 of `Research[26]`; where
  `Research[29]` marks one, each trade adds `1 + Grid_Bonus(169) + EventShopOwned(40)`.
  The Potluck bundle (`bon_u`) adds up to 10 to **every Glimbo upgrade, whatever its base
  max**, and to every other upgrade whose base max is 2 or more. (The brief and the answer
  on #8 gave the base-max condition for every upgrade.)
- **`Minehead.Glimbo_Cost`**: `floor(max(1, (1 + 2.5n) · growthⁿ · max(.1, 1 − .25·shop38) ·
  max(.2, 1 − Companions(57)/100)))` below 1e9, unfloored above.

## Decisions

1. **Slab tabs: `Module:Slab` draws them.** It counts the Slab's Cargo rows and writes the
   Tab Box with one `#cargo_query` per 500 rows; a 2,001st item adds a tab without an edit.
   The article becomes one `#invoke`. Reason: a typed bound goes stale on every build, and a
   count in one label still leaves the tab count and query limit typed.
2. **Item names: every subject names an item through `Source.item_name`**, and a check
   inside `wiki-data` / `wiki-update` runs on the pages they already build: an object
   carrying a renamed item's id (`[wiki_names]`) beside that item's game name is flagged.
   Reason: no extra build; it catches the next subject that reads a display name directly.
3. **Vault cards: a "Max LV raised by" line** on each card naming Glimbo (with the VIP Pass
   doubling where the game boosts the upgrade), Potluck +10 and Gilded Awnings +25, linked,
   amounts drawn from the rule; no line where nothing raises the max.
4. **Gilded Awnings on the Upgrade Vault page** is a source row of the existing Vault Max
   Level table, drawn from the rule, with Potluck's scope corrected there.
5. **Glimbo calculator: a "Trades" box per trade** gives the next trade's cost and the
   materials spent on trades 0..n−1, before discounts; the page's Glimbo Trade Cost table
   lists the discounts.
6. **Bonus-source tables** are new stat lines in `overrides/names/stat_names.toml`, drawn by
   `{{BonusModifiers}}`: Research Points, Magnifiers, Kaleidoscopes and Optical Monocles on
   Research; Marble and Parchment drop rate on Royal Guardian; Organic Labels on Farming,
   whose effect (a labelled Exotic Market upgrade's bonus ×2 and its levels per purchase
   ×1.5) is drawn from the code.
