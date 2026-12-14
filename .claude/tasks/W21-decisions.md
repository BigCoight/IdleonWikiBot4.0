# W21 decisions

The master session's rulings, 2026-12-14.

1. **Caverns data shape.** Main's Caverns subject keeps its own shape, and `Module:Caverns` is rebuilt on the live module to read it. W115b's rebuild lands later with its own module change. Cherry-picking W115b's Caverns commits was refused: they pull in W115b's place-index and declaration layer (088aa9f1b and the Arcade declarations, `across.py`, `membership.py`). Before any key changes, every key the live module and other modules read is listed.
2. **The `values` table.** A subject's `Values` blocks sit beside its declared `values` table; a block at a held path refuses.
3. **Card chances, when a card's own monster gives none.** In order: another source's chance, with the source named in the cell; a formula note where the game's rule takes a player input (critters, souls); "100%" where the source is certain; else a note naming the condition. A certain source wins over a chance source. No cell is blank, and no chance shows without its source.
4. **Snail Mail.** The daily reset's grant is the "Snail Mail Gain" stat and its bonus rows. A second table, "Other Snail Mail sources", lists each Spelunking chapter's fixed Snail Mail reward (reward kind "c").
5. **Slabby Research under POW.** The lists bind a rule's literal arguments to its inputs and read only the branches those leave, so a Slab bonus lists only under the stat that reads its index.
