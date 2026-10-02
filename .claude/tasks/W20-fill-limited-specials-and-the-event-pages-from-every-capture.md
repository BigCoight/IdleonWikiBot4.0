# Task W20 — Fill Limited Specials and the event pages from every capture

**Model:** Opus · **Size:** L · **Touches:** `core/wiki/subjects/`, `wiki/`, `Gem Shop/Limited Specials`, the `Events/` pages, `Events/Shop`, history repositories read across archived builds

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, then
W3's decisions (the event hubs and one subpage per edition) and Task 10's Part 4,
the event shop history: [`tasks/done/10-build-the-repositories-for-the-remaining-hand-written-tables.md`](done/10-build-the-repositories-for-the-remaining-hand-written-tables.md).

## What the maintainer asked, as given

> We also want to, using all previous captures, try and update the
> https://idleon.wiki/wiki/Gem_Shop/Limited_Specials and Events pages given we
> should have all previous steam versions
>
> W20 needs to fill all, we have all captures of the game in archive-old.
> Also add event shops to w20 including the years they were active

## What there is, measured 2026-10-02

- **Every capture of the game, in two archives** (read both from the main
  checkout; a worktree has neither):
  - `archive/index.json`: **53 captures, stated 1.00 to 1.22**, Steam build
    numbers on the newest four (1.20 build 24938667 to 1.22 build 25394689).
  - `archive-old/index.json`: **167 captures of the older series**, stated
    1.57 to 2.41, and 64 with no stated version, labelled by date
    (`2021-04-02`). `extract` reads an old-series label (`O1.81`, a date) from
    `archive-old/` (`core/cli/extract.py`).
  - Re-read both indexes rather than trusting these counts.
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

**The task fills all of it**: every Limited Specials period, every event
edition and every event shop item, across both archives, not only what the
newest captures reach.

- **`Events/Shop` with the years each item was active** (moved here from W16):
  the page is 45 typed rows. `EventShopHistoryRepo` covers the newer archive
  only (8 editions, 88 sales, 56 upgrades); this task extends the history to
  `archive-old`, so each item carries every edition and year that sold it, and
  draws the page from it.
- **W16 built most of Events/Shop before it moved here** (W16 stopped there,
  2026-10-02). Build on it; do not redo it:
  - **On the wiki**: `Module:EventShop/data.json` (56 upgrades, this build's
    price, and an `earlier` list of each archived build's other price or
    name), `Module:EventShop` (`p.shop`), `Data:Event Shop Notes` (44 notes:
    every Source cell word for word, More Storage carried on Storage Chest's,
    two "Works like Sacred Methods Pack" lines, two picture names, one typo
    fix), seven uploaded pictures (Noble Sluggo, 6 Star Cardifiers, Elegant
    Ribbons, Fishmaxxing, Dough Roller, Bejeweled Ladle, Boat Discount), and
    the drawn table on `User:BigCoight/sandbox/Events/Shop`.
  - **Not done**: the `Events/Shop` article itself (revision 93674), held by
    the maintainer until the earlier builds were archived; they now are.
  - **On W16's branch, reaching `main` when W16 merges**:
    `core/wiki/subjects/event_shop.py`, `tests/test_wiki_event_shop.py`, and
    the maintainer's three decisions in
    `context/decisions/drawing_hand_written_tables.md`: price history on hover,
    More Storage as a note, and the wiki's description additions as a line
    under the game's text. Residue: W16's commit `a9a66872`.
  - **Order**: the Events/Shop part starts after W16 merges (merge `main` into
    this branch then). Limited Specials and the event editions need not wait.

## How it runs

1. **Read-only: what each capture holds.** For every capture: the Gem Shop's
   limited offers (where the game defines them, and whether a capture holds
   the lineup or only the current one), and each event's data (shop, drops,
   minigame odds, dates), across both archives. Laid against the live pages: which periods and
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
- `Events/Shop` drawn from the history, each item with the years and editions
  it was sold in.
- A new build's `update` adds its specials, events and shop items without
  re-reading either archive.
- No render shows an error, `<BAD NUMBER>` or `1 in INF`.
