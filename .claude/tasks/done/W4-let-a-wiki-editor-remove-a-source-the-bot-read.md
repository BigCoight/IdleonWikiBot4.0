# Task W4 — Let a wiki editor remove a source the bot read

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `wiki/Module_ItemSources.lua`, `wiki/Template_ItemWrittenSourceStore.wiki` · **Parked** by the maintainer: "Yes, but not right now".

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

**An editor can correct a bot-read source but cannot delete one.** A
`{{ItemWrittenSourceStore}}` call whose `Source` matches a row in
`ItemSourceData` replaces that row's label, `Chance` and `Quantity`; nothing
drops the row. A source the game's files carry and the wiki should not show has
no answer on the wiki side.

## The shape

A flag on the same template, matched the same way:

```
{{ItemWrittenSourceStore|Item=Book Stamp|Source=Mining Motherlode|Remove=yes}}
```

`Module:ItemSources` already finds the matching read row in both `p.render` and
`p.summary` -- the loop calling `same_source()`. A removal drops the row there
instead of rebuilding it, and does not fall through to the editor's-note table
the way an unmatched call does.

It has to count in `p.bulk` too: an item whose last source is removed is not
obtainable, and `known` is what puts it in that table.

## What it costs

`Remove` is a new column on `WrittenSourceData`, so:

1. the `#cargo_declare` in `Template:ItemWrittenSourceStore` changes,
2. **Create data** on `Special:RecreateCargoData/ItemWrittenSourceStore`, which
   empties the table,
3. every page calling the template is null-edited to refill it.

Step 3 is the expensive one and is already solved: `.claude/scratch/refill_written.py`
null-edits the pages a rebuild left empty. Measured 2026-09-13 on the
`Chance`/`Quantity` columns: the rebuild left 757 of 1,472 rows, the script put
back the rest over **808 pages in about 20 minutes**, and made no revision --
MediaWiki writes none for a null edit, so no page history shows the bot.

## Two things to settle first

**A removal is invisible.** The reader sees a source that is absent, with
nothing saying an editor judged it wrong. An overwrite carries `SpecialText`
and shows its own correction. Whether a removed row should leave a visible
trace is a presentation decision nobody has made.

**A systematic error belongs in the bot, not on the page.** `overrides/tables/`
and `core/wiki/omit.py` fix a source once in the data instead of once per page.
The spelunking-to-Mining labels were 90 rows over 20 pages and one line of
`overrides/tables/skill_drops.toml`; done from the wiki they would have been 20
hand-edited pages. This feature is for a correction that is true on one page
only.

## Where

`wiki/Module_ItemSources.lua` -- `p.render`, `p.summary`, `p.bulk`, and the
`same_source()` match they share. `wiki/Template_ItemWrittenSourceStore.wiki`
holds the declaration and the parameter table.
