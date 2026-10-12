# Task W50 — Issue #5: tooltip marks filled with numbers, and the item tooltip's recipe and sources

**Model:** Opus · **Size:** S · **Touches:** the Cooking subject (ribbons) and any subject whose tooltip text keeps `{` or `}`, `Template:ItemDetails` and what it reads (ItemUses, ItemSources)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, short reports.

## Source

GitHub issue #5, two items found 2026-10-13, as given:

1. On `Module:Cooking/data.json`, in ribbons, value for `emperor` and `jelly`, they should display the actual number in place of `}` and `{` so `1.20` instead of `}` and `5%` instead of `{`. Fix this for all tooltips where there's `}` or `{` that needs to be replaced by an actual number.
2. Update `Template:ItemDetails`'s tooltip to also show the material costs for any items that are crafted at the anvil (so a brief recipe display), and for items that are dropped from any enemies or other sources, list out a few sources then if there are too many sources, display `and [number] other sources`

## How it runs

1. **Read-only, a stop**: every published text still holding a game mark (`{`, `}`) where a value belongs, counted per subject, with the value each takes; the tooltip drafted on the sandbox with a crafted item and a many-source item.
2. **Publish** with the maintainer's go.

## Acceptance

No published tooltip shows a bare `{` or `}` where the game writes a number; the item tooltip shows a recipe's materials and up to a few sources with "and N other sources". Issue #5's boxes ticked on merge. **CHECK, DON'T RECALL.**
