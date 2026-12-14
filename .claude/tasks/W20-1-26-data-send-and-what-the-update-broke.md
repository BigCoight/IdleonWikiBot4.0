# Task W20 — 1.26 data send, and what the update broke

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M. The update report lists what to fix; the rest is the standard send per data page, each with a go.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The update to 1.26 (captured 2026-12-14). The checklist is `.claude/context/updates/1.26-checklist.md` and the report is `generated/exported/1.26/update_report.json`. Read `.claude/context/updates/1.24.md` first.

## The work

1. **Broken fact:** `tiny_cog_bonus` refuses on 1.26. Its labels piece matches twice, because the game added the long forms (`x_Total_Flaggy_Rate`, …) beside `Flaggy`/`Build`/`XP`. `Module:Construction/data.json` reads it. Fix the shape so it reads one site without typing which one; `TinyCogBonusFacts` goes back to 33 rows. `latest/` stays held until this passes.
2. **Report sections 3–3d:**
   - Sushi gained a row: check that the new row is exported.
   - Judge the stale `CompanionRepo 'r0d'` verdict.
   - Judge the 29 text-against-effect rows in `text_effect.toml`, and report each mismatch to issue #2 as the standing rule says.
3. **The 1.26 data:**
   - 15 new monsters, maps and spawns, with 14 new cards and card drops;
   - 75 Vault upgrades changed, 78 cards changed, 33 event boxes changed;
   - a new companion and a new card set bonus.

   Run `wiki-data` / `wiki-update` dry runs for every data page that changes. Swap-render the articles that read each one, then send each with the maintainer's go, data first and then modules. Purge only the readers a change reaches.
4. **Wiki changelog:** after the data sends, the 1.26 version changelog. Its upload goes as the maintainer chooses (see the board's combined-tables note).
5. **Pictures:** 349 new and 131 redrawn art files. Link existing wiki files by SHA-1, then plan the missing ones with `wiki-files` and upload them with a go.

The new systems (Daily Gifts, the Resource Fund, Ore Munch) are W19's, not this task's.

## Acceptance

- The update report shows no refused fact, and `latest/` is updated.
- Every changed data page is live with the maintainer's go, and every reader renders with no errors.
- The 1.26 changelog page is up.
