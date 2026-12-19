# Task C3: data page diffs show only real changes

**Model:** Opus · **Effort:** `medium` · **Size:** M.
- Three mechanical causes, each fixed once in the shared writer, with a test.
- The judgment left is which fields are positions, and where the position lists live instead.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

The 1.27 send rewrote far more of each data page than the game changed. On `Module:Item/data.json`, about 1,750 of 2,523 rows changed only `slabOrder`. On `Module:ItemSource/data.json`, about 1,000 rows changed only `ordering`. On `Module:UpgradeVault/data.json`, rows came out with their fields reordered and `total_cost` changed in its last digits (10965726321.493355 → …493359). The maintainer reads these diffs on the wiki, and the noise hides the real changes.

## The work

1. **Stable field order.** Write every data page row in its model's declared field order, whatever order a `Combined` joins its columns in. A test builds one combined row through two join orders and gets the same JSON.
2. **No float noise.** Round computed decimals to about 12 significant digits in the shared JSON writer, so summing in a different order can't change the output. Integers and values read straight from the game stay as they are.
3. **Positions as lists, not per-row numbers.**
   - Publish a list's order once, where one inserted entry renumbers every row after it: the Slab order as its own list (for example in `Module:Slab/data.json`, or a list on the Item page), and a drop's place in its table as the table's row order.
   - Update `Module:Slab` and any other reader to read the order from there.
   - List every reader of `slabOrder` and `ordering` first, live modules included. Remove the per-row fields only once no reader is left.
4. **Check:** redraw 1.26 → 1.27 for Item, ItemSource and UpgradeVault, and show that the diff now holds only real changes. Run the touched tests, then ruff and mypy.

## Out of scope

Sending: the master brings the dry run, and the maintainer gives the go.
