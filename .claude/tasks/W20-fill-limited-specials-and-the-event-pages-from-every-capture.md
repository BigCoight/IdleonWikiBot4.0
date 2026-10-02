# Task W20 — Fill Limited Specials and the event pages from every capture

**Model:** Opus · **Size:** L · **Touches:** `core/wiki/subjects/`, `wiki/`, `Gem Shop/Limited Specials`, the `Events/` pages, history repositories read across archived builds

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, then
W3's decisions (the event hubs and one subpage per edition) and Task 10's Part 4,
the event shop history: [`tasks/done/10-build-the-repositories-for-the-remaining-hand-written-tables.md`](done/10-build-the-repositories-for-the-remaining-hand-written-tables.md).

## What the maintainer asked, as given

> We also want to, using all previous captures, try and update the
> https://idleon.wiki/wiki/Gem_Shop/Limited_Specials and Events pages given we
> should have all previous steam versions

## What there is, measured 2026-10-02

- **The archive**: `archive/index.json` lists **53 captures, stated 1.00 to
  1.22**. Steam build numbers are recorded for the newest four (1.20 build
  24938667 up to 1.22 build 25394689). New captures were added on 2026-10-01
  and 2026-10-02 by the Steam build catalogue session; re-read the index rather
  than trusting this count.
- **`Gem Shop/Limited Specials`**: 20,340 bytes, one section per period
  ("September 18, 2026 – Current" back to "November 6, 2025 – November 23,
  2025", 12 periods), each with a banner picture and a typed table: Image,
  Name, Description, Max Purchases, Gem Costs (base, increment, final, total).
- **The event pages**: W3 split them into hubs and one subpage per edition,
  drawn from the build each edition ran in where W3 could read it.
- **The precedent**: Task 10 Part 4 built `EventShopHistoryRepo`: every item any
  event's shop sold, with each edition and build, filled once from the archived
  builds (`archive/<hash>/event_shop.json`) and extended by `update`, never
  re-read from scratch.

## How it runs

1. **Read-only: what each capture holds.** For every capture: the Gem Shop's
   limited offers (where the game defines them, and whether a capture holds
   the lineup or only the current one), and each event's data (shop, drops,
   minigame odds, dates). Laid against the live pages: which periods and
   editions the captures can fill, which they confirm, which they contradict,
   and which only the wiki knows. **This is a stop**, with the questions.
2. **The history data**: one history per subject, in Part 4's shape (filled
   once from the archive, appended by `update`), reached through a repository.
3. **The pages, with the maintainer's go**: Limited Specials drawn from its
   history, one section per period, the banner pictures kept; the event
   editions filled where the captures hold them; everything only the wiki
   knows carried word for word and labelled as the wiki's.

## Open questions

1. **Dates**: a capture carries its build, not the day a special started.
   Periods by build (the build that introduced and the one that removed an
   offer), with the wiki's dates kept as the wiki's?
2. **Limited Specials' shape**: kept as one section per period, or one table
   with a period column?
3. **Repositories**: may this task build the history repositories itself, as
   W6, W13, W14, W3 and W15 did, or do they go to the Master Architect?
4. **Contradictions**: where a capture and the page disagree, is the capture's
   value published, with the change listed in the report?

## Acceptance

- Part 1's per-capture inventory, with the questions answered, before code.
- Every period and edition the captures hold is drawn from data; every
  wiki-only fact is carried word for word, counted before and after.
- A new build's `update` adds its specials and events without re-reading the
  archive.
- No render shows an error, `<BAD NUMBER>` or `1 in INF`.
