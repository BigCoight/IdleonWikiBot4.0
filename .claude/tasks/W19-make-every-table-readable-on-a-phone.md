# Task W19 — Make every table readable on a phone

**Model:** Opus · **Size:** M · **Touches:** `wiki/Module_GameTable.lua`, a TemplateStyles page, a proposed rule for `MediaWiki:Mobile.css`, `standards/wiki_editing.md`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What the maintainer asked, as given

> Some tables are absolutely unreadable on mobile, how can we fix this?
>
> It does effect a lot of tables though, not just w13s

The example was Gaming's "The Palette": 15 colours as 8 table columns at
`width:100%`, about 45px a column at a phone's 375px, words broken letter by
letter. W13 Part D redraws that table and the Superbits as cards. This task
fixes the rest.

## What there is, measured 2026-10-01

- **The wiki** runs MobileFrontend and TemplateStyles. `MediaWiki:Common.css`
  is empty; `MediaWiki:Mobile.css` is 13,096 bytes with rules for
  `.bubble-table` and `.droptable` and none for `.wikitable` in general.
  TemplateStyles pages in use: `Template:CurrencyIcon/styles.css`,
  `Template:Reflist/styles.css`, `Template:AreaMapDisplay/styles.css`.
- **Bot tables**: 31 modules draw through `Module:GameTable` (`p.draw`), from
  Alchemy to Zenith Market.
- **Other tables**: [`context/state/wiki-table-catalogue.md`](../context/state/wiki-table-catalogue.md)
  lists 605 hand-written tables on 174 articles; tables drawn by row templates
  and Cargo queries are on many more.

## How it runs

1. **Read-only: the survey and the design.** Every article with a table,
   rendered at 375px in the browser pane (`resize_window` preset `mobile`):
   which tables overflow, squeeze or break words, grouped by cause (too many
   columns, `width:100%` on a wide table, a card grid laid out as columns,
   fixed widths). The design for each cause, shown on real pages. **This is a
   stop**, with the questions.
2. **The fixes, each with the maintainer's go:**
   - **One site-wide rule for every `.wikitable` on a phone**: the table scrolls
     sideways in its own box rather than squeezing, and cells do not break
     words. It belongs in `MediaWiki:Mobile.css`, which the bot does not edit:
     the rule is written, tested on the sandbox through a TemplateStyles copy,
     and handed to the maintainer to paste.
   - **`Module:GameTable`**: the same wrapper on every table it draws, with its
     CSS in a TemplateStyles page, so the bot's tables work whatever the site
     CSS says. W13 Part D adds the card helper (`p.cards`) to the same module;
     merge `main` before touching it.
   - **Card grids** other than the Palette and Superbits (bubble cards and the
     like), moved to W13's card helper where the survey finds them.
3. **The rule for later tables**, in the guide: every new or changed table is
   rendered at 375px before it is published.

## Open questions

1. **Site-wide or per table**: the `MediaWiki:Mobile.css` rule, applied by the
   maintainer, covers every table at once, hand-written ones included. Or
   only the bot's tables and the worst hand-written ones?
2. **Scroll or reflow**: wide tables scroll sideways, or reflow into one card
   per row on a phone?
3. **Desktop**: nothing changes on a desktop, or may the same fixes apply there?

## Coordination

W13, W16 and W18 are running and draw through `Module:GameTable`. A change to
the live module reaches every page that uses it at once: it is additive (a
wrapper, no change to what a table holds), rendered on a page from each of the
31 modules before and after, and published with the maintainer's go. The
running tasks merge `main` to pick it up.

## Acceptance

- The survey: every table that fails at 375px, by cause, before and after.
- The bot's tables render at 375px with no squeezed columns and no word broken
  mid-word, and unchanged on a desktop.
- The `MediaWiki:Mobile.css` rule, tested, handed over with what it fixes.
- The guide carries the 375px rule.
