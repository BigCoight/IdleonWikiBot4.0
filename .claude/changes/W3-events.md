---
task: W3
bump: minor
format: true
renderer: false
---
- **Event editions are drawn from the build that ran them.**
  `Module:Events/data.json` (`core/wiki/subjects/events/`) holds eight
  editions, Summer Break 2025 (1.00, Buried Treasure only) to Cropfall 2026
  (1.22), listed with their evidence in `overrides/wiki/event_editions.toml`.
  Each edition's minigame tiers and odds, shop lineup at its prices, boxes and
  item uses are read from its own build; names from the build generated from.
- **Box conditions as fields.** The roll reader writes a state test comparing
  an account slot with a number as `account_tests` (`SlotComparison`, the slot
  on the left) and an account slot set to a literal as `account_settings`; the
  event box reader writes each box's opened counter (`counter`: slot 25,
  raised before the roll, in every edition box). A box table folds its leaves
  to one row per draw range, quantities by count band, and the milestone prize
  (the 400th Cropfall Basket's Falloween Nametag, once).
- **`Module:Events`** draws `prizes`, `shop`, `box` and `uses` through
  `Module:GameTable`: amounts through Numdisplay, chances through
  Chancedisplay, prices in full.
- **Wiki (the maintainer's go):** `Module:Events/data.json` and `Module:Events`
  created; Cropfall created (hub and 2025, 2026); Giftmas, Anniversary, Summer
  Break, Valenslimes Day, Goldrush, Easter and Falloween split into an overview
  hub and 28 edition subpages, wiki text word for word, the eight archived
  editions' tables drawn from the game; `Events` links Cropfall. 34 pages read
  back equal; none renders an error, `<BAD NUMBER>` or `1 in INF`. 345
  datarows moved with their edition or kept on the hub. Decisions 450-468 in
  `context/decisions/events.md`.
- **For the architect:** after merging, re-extract the facts of the eight
  edition builds on `main` (`extract --version <label> --facts-only` for 1.00,
  1.02, 1.04c, 1.07, 1.09a, 1.14a, 1.19b, 1.22), or `Module:Events/data.json`
  cannot be regenerated there. Left in the sandbox:
  `User:BigCoight/sandbox/Events/Cropfall`, `/2025`, `/2026`.
- **Rule for the guide:** `Sources/datarow` stores from any namespace; a
  sandbox copy of a page shows its datarows inside `<pre>`, never as calls.

`format: true`: `export --only EventBoxRepo` on 1.22 with `main`'s code and
this branch's: the rows gain `accountTests`, `accountSettings` and `counter`,
none removed; 726 rows become 727, the Giftmas Present 2024 (`Quest92`) path
that sets the counter to 1500 no longer merged with the one that does not.
`renderer: false`.

**Suite.** Run in the worktree `wt-W3` with the eight edition builds in its own
`generated/`: the touched test files (`test_wiki_events`, `test_event_boxes`,
`test_rolls`, `test_event_readers`, `test_event_gap_readers`,
`test_wiki_subjects`, `test_wiki_data_pages`) 67 passed. The full suite was not
run. `ruff check idleonwikibot tests`: clean. `mypy`: 80 errors in 7 files, the
same count before this change; none in a file this task touched.
