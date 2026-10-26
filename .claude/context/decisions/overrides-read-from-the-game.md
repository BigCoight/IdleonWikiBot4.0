# Overrides the game holds: per-file rulings (2026-10-26)

Settles the O3 and O6 points of [`review/register.md`](../review/register.md) that the code contradicted, and how far H6/H7 go. Measured on the 1.24 sections and bundle.

| File | Measured | Ruling | Reason |
| --- | --- | --- | --- |
| `tables/spelunking_chapters.toml` | The names are the item names `Spelunking0`–`6` (`Chapter_One\|'The_Fear_Within'`); the file has sentence case ("The fear within"); 3 of 7 equal. | **Read from the game.** All seven from the items; chapters 1–4 change to the game's case; the file is deleted. | The bot publishes what the game says. |
| `tables/cauldrons.toml` | The code draws `POWER_CAULDRON`, `QUICC_CAULDRON`, `HIGH-IQ_CAULDRON`, `KAZAM_CAULDRON` (a branch per `_DummyNumber`); `Vials` and `Liquid Shop` are in no code (`Liquid_Shop` only in the patch notes). The register's "5 of 5" is wrong. | **A shape reads the four; the file keeps only a spelling** ("High-IQ Cauldron", as `talent_names` does) **and the two names the game lacks**, count-checked. No page change. | The bot's capitalisation gives "High-iq"; the wiki's spelling is kept as a spelling, not as a list. |
| `wiki/wiki_pages.toml` | 85 `[[npc]]`, 747 `[[item]]`, 686 `[[set]]`; only one value is read: Dog Bone's title `Dog Bone (NPC)` (`core/wiki/prose.py`). | **The title comes from the colliding-names logic** (`item_tables.toml` `wiki_names`, which already holds `npc:Dog_Bone`); the file is removed. | The maintainer: "This should be in the naming logic we have, for colliding names". |
| `tables/talent_names.toml`, `tables/gem_shop.toml` | No row equals the game's text: talent rows are the wiki's capitalisation of all-caps text; `MTXinfo` names no section. | Kept; both are already checked. | Ruling O3: only rows equal to the game's text are dropped. |
| `tables/enemy_pages.toml` | 10 of 14 titles equal the game's name. | Kept: those rows say a monster outside the card order has an article; they become a list of monsters. | Not redundant: the claim is the article, not the title. |
| H6, H7 stylesheets | 7 breakpoints, 11 literal colours in three widely used sheets. | **A `wiki-check` line** reporting any breakpoint other than 850 px and any colour not a `var()` fallback; the edits drafted on sandbox copies and **each sheet saved once, at the end, with a go**. | One save per widely used sheet. |
