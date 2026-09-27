# Task W3 — Publish events from the game files, one subpage per edition, and create Cropfall

**Model:** Opus · **Size:** L · **Touches:** new `repos/` for events, `core/wiki/`, `wiki/`, the `Events/` pages

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

The event pages are hand-kept, every edition of an event is on one page, and
**Cropfall has no page at all**. The maintainer wants:

- every event's data from the game files: minigame plays (the probability of
  each prize tier), event drops, the event shop, and the rest;
- one subpage per edition, as `Events/Giftmas/2025`, `Events/Giftmas/2024` …;
- a Cropfall page;
- what the game files do not hold kept as the wiki has it, such as Daily Dig
  locations.

## Research first

**Most of this is in the game's code, not in tables.** On 1.22 the bundle names
`EventShop` 155 times (assets and code), Giftmas 77, Falloween 76 and Cropfall 7
(`OpenCropfallBasket`, an event box). No extracted section is named after an
event. Measure before designing:

- where each event's shop, drops and minigame odds are defined (`N.js` via
  `load_bundle()`; the harness in `harness/` can run a function);
- whether the running edition is the only one the current files describe. The
  archive holds 53 captures, 1.00 to 1.22, each with its bundle, so an older
  edition may be read from the build that shipped it;
- what the current `Events/` pages carry that the game does not.

The current pages: Anniversary, Easter, Falloween, Giftmas, Goldrush, Idle
Skilling Crossover, Shop, Spring Splendor, Summer Break, Valenslimes Day,
Valentslimes Day (a second spelling), iOS Release.

## Open questions

1. **Past editions:** read from the archived build that shipped each one where
   the archive has it, and the wiki's existing text moved to the older subpages
   otherwise?
2. **The hub:** does `Events/Giftmas` become an overview linking the editions,
   and what does it keep?
3. `Events/Valenslimes Day` and `Events/Valentslimes Day`: which title stays?

## Acceptance

- **Every number drawn through `{{Numdisplay}}` and every chance through
  `{{Chancedisplay}}`**, chosen per field as the guide's Numbers section says;
  an exact price written in full. A render shows no `<BAD NUMBER>` and no
  `1 in INF`.
- A written finding of where each event's data lives, before any code.
- Each event's shop, drops and minigame odds published from the game, with a
  test per event on the build it is read from.
- Edition subpages created with the wiki's facts carried word for word: the
  migration checks, as in `.claude/scratch/npc_migrate.py`.
- A Cropfall page.
