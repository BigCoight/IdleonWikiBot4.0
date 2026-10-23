# Task W95 — Issue #8: the Slab, Witch Hat links, the Upgrade Vault and Glimbo, and bonus-source tables

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts", "Go easy on the wiki's server" and "Design on sandbox copies" sections above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #8 (BigCoight/IdleonWikiBot4.0), the nine items added 2026-10-22. One is answered (Gilded Awnings, below); eight are this task's. Tick each on #8 when it is live.

## Part A — bugs

1. **Slab: `Tome Immortal Nametag`.** The latest Steam hotfix removes it from the Slab. It needs the hotfix captured by `update`, which the maintainer starts (ask for the manifest id); then the Slab data follows the build.
2. **Slab tab ranges.** The Slab's tab labels say 1501–1927 when the Slab holds 1,931 items: draw each range from the Slab's count, never typed.
3. **Every `EquipmentHats145` link reaches `Witch Hat (Halloween 2026)`.** W93 gave items sharing a name their own page in the item data (`item_tables.toml` `[wiki_names]`); the Item data is live. Every other subject, source and data table that names an item by display name (the Halloween Treat box on `Module:Events/data.json`, item sources, drop tables, shops) must take the item's wiki page the same way. Same for `EquipmentHats36` (`Halloween Pumpkin (Hat)`). Find every reader with a check, not by hand.

## Part B — the Upgrade Vault and Glimbo

From the 1.24 rule `Summoning.VaultUpgMaxLV` (read it again from the newest build):

- `VaultUpgMaxLV_most(t)` is `25 * EventShopOwned(65)` for the 54 upgrades in `Research[63]`, else 0: **Gilded Awnings** (event shop 65, "+25 Max LV for most of the Upgrade Vault") adds +25 on its own, Glimbo or not.
- The 22 upgrades in `Research[26]` take Glimbo trades (`Research[12]`); where `Research[29]` marks one boosted, each trade adds `1 + Grid_Bonus(169) + EventShopOwned(40)` (**Glimbo VIP Pass**, "Each Glimbo Trade boosts Vault Max LV by +2 not +1").
- A bundle (`bon_u`) adds up to +10 to every upgrade with a base max of 2 or more.

4. **Each vault upgrade's card says which of these can raise its max** (Potluck, Glimbo trades, Gilded Awnings, the bundle), drawn from these lists.
5. **The Gilded Awnings explanation** on the Upgrade Vault page, from the rule (the answer posted on #8).
6. **Glimbo's Swap Meet calculator**: materials required for an input of trades already done, the cost formula read from the game into the gadget's formula language.

## Part C — bonus-source tables

7. **Research**: a Bonus section with every source of Research EXP multiplier, of Research Points, and of Magnifiers / Kaleidoscope.
8. **Royal Armory** (`Royal Guardian#The_Royal_Armory`): below the upgrades table, every source of Marble drop rate and of Parchment drop rate.
9. **Farming, Exotic Market**: an `Organic Labels` sub-section, what they do and their exact effects and multipliers, with the formula.

All three through the bot's bonus-list machinery (the one behind the Skillingbonus tables), read from the rules: each source with its stacking (additive, multiplier) and value.

## Order

Part A first (A1 waits on the maintainer's capture; A2 and A3 do not). Parts B and C after, either order. Every wiki write with the maintainer's go, widely used modules on sandbox copies first.

## Acceptance

Each item live, checked on the page, ticked on #8 with a comment. No hand-typed game value. Tests check invariants. **CHECK, DON'T RECALL.**
