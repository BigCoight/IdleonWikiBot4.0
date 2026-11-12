# What is left of L1

Parts 4 and 6 are committed. Parts 1, 2 and 5 are open.

- **Part 1** (saved 1.21 `_rules.json` is 1,499 rules against 1,678 derived; name every reader of a saved `_rules.json`; say what else on disk is behind) -- not started.
- **Part 2** (six files past 1,300 lines; byte-identical generated output; verdict on the other 55) -- not started.
- **Part 5** has no tool to satisfy it: the sweep that produced `gather(...).unclassified` and the "Unclassified fields" section was removed with the word-matching route (`4e475eeb3`), and `reports/bonuses.md` still lists 19 fields from before it. `bonus_fields.toml` is now read by `repos/_core/overrides/bonuses.py` and the labelling tools only. Decide whether the 21 fields still need entries, or the stale report section goes.
- **Part 6** left two section-index entries a rule named inside a world group: `TaskShopDesc[3]` = `Dist` and `[5]` = `coin` (`overrides/names/section_indexes/TaskShopDesc.toml`). The tool no longer writes them; the writer keeps existing entries, so they stay until someone removes them.
