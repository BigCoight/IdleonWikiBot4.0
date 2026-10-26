# Overrides the game holds: per-file rulings (2026-10-26)

Settles the O3 and O6 points of [`review/register.md`](../review/register.md) that the code contradicted, and how far H6/H7 go. Measured on the 1.24 sections and bundle.

| File | Measured | Ruling | Reason |
| --- | --- | --- | --- |
| `tables/spelunking_chapters.toml` | The names are the item names `Spelunking0`–`6` (`Chapter_One\|'The_Fear_Within'`); the file has sentence case ("The fear within"); 3 of 7 equal. | **Read from the game.** All seven from the items; chapters 1–4 change to the game's case; the file is deleted. | The bot publishes what the game says. |
| `tables/cauldrons.toml` | The code draws `POWER_CAULDRON`, `QUICC_CAULDRON`, `HIGH-IQ_CAULDRON`, `KAZAM_CAULDRON` (a branch per `_DummyNumber`); `Vials` and `Liquid Shop` are in no code (`Liquid_Shop` only in the patch notes). The register's "5 of 5" is wrong. | **A shape reads the four; the file keeps only a spelling** ("High-IQ Cauldron", as `talent_names` does) **and the two names the game lacks**, count-checked. No page change. | The bot's capitalisation gives "High-iq"; the wiki's spelling is kept as a spelling, not as a list. |
| `wiki/wiki_pages.toml` | 85 `[[npc]]`, 747 `[[item]]`, 686 `[[set]]`; only one value is read: Dog Bone's title `Dog Bone (NPC)` (`core/wiki/prose.py`). | **The title comes from the collision rules in code** (below); the file is removed. | The maintainer: "This should be in the naming logic we have, for colliding names". |
| `tables/talent_names.toml`, `tables/gem_shop.toml` | No row equals the game's text: talent rows are the wiki's capitalisation of all-caps text; `MTXinfo` names no section. | Kept; both are already checked. | Ruling O3: only rows equal to the game's text are dropped. |
| `tables/enemy_pages.toml` | 10 of 14 titles equal the game's name. | Kept: those rows say a monster outside the card order has an article; they become a list of monsters. | Not redundant: the claim is the article, not the title. |
| H6, H7 stylesheets | 7 breakpoints, 11 literal colours in three widely used sheets. | **A `wiki-check` line** reporting any breakpoint other than 850 px and any colour not a `var()` fallback; the edits drafted on sandbox copies and **each sheet saved once, at the end, with a go**. | One save per widely used sheet. |

## Name collisions are resolved in code (2026-10-26)

The maintainer: "There should be code somewhere, not an override, to handle collisions." Measured: no code resolved them; `core/wiki/shared_names.py` only reported two Slab items sharing a name, and every resolution was a `[wiki_names]` row in `tables/item_tables.toml`.

**Ruling: rules in code, the wiki's own choices stay as rows.** A resolver finds every title shared across items, NPCs, monsters and cards and applies the rules: a dungeon copy takes `(Dungeon)`, an NPC beside an item takes `(NPC)`, an item beside a monster or card page takes its type word. The rows those rules produce are dropped. The Halloween hat's year, `Ghost (Event)`, `Eclectic Ordeal VI`–`X` and `Dancing Coral` stay in `[wiki_names]` as the wiki's choices. A build with a collision that no rule or row settles is refused, across every kind, not only the Slab.

**Measured after the ruling (1.24):** of 13 NPCs sharing a name with an item or monster, only Dog Bone had a `(NPC)` page, and its item has left the game; the rest are placeholder monsters and NPCs for map UI with one page between them. So no NPC rule: Dog Bone's row is dropped (the maintainer: "the dog bone collision should be gone"). The maintainer: "Hats should go to Premium Helmet in the naming logic": an item of type `Premium Helmet` sharing a monster's name takes `(Hat)` (`TYPE_WORDS`), which titles Halloween Pumpkin (its row dropped) and Snowman (new: `Snowman (Hat)`, a page the wiki does not have yet; the hat linked the enemy's page before).
