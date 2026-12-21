# Task W24: Gift Codes' availability, and the separator on Portal Requirements

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S. Both causes are known; one column to build and one template edit.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #14: the Portal Requirements and Gift Codes boxes. Its two Arcade boxes belong to W115.

## The work

1. **Availability on `Daily_Gifts#Gift_Codes`.**
   - A column reading `December 13, 2026 – Current` while the newest build holds the code, and `<start> – <end>` once a build drops it. Rows sorted by release date.
   - Dates are worked out from the archive: a code's start is the publication day of the first build whose `GiftCodes` holds it, its end that of the first build without it. Measured 2026-12-22: five codes first appear in 1.26, `MERRYXMAS` in 1.27; 1.25 holds none.
   - Find how the repository already reads a row's first and last build (the event, Limited Specials and Arcade histories do) and use that; never type a date.
   - `DailyGiftCodeRepo`, `subjects/account/daily_gifts.py`, `Module:DailyGifts` (read the live module first).
2. **The stray `\s` on `Portal_Requirements`.** `Template:PortalRequirementsTable/row` passes `\s` as `arraymap`'s separator, which prints as it is. `&#32;` in its place gives a plain space (checked with `action=parse`).

## Acceptance

- A test on a cut of builds: a code that stays, a code that arrives, a code that leaves.
- The two pages rendered with no script error, the change list shown, then **the maintainer's go in the session before each wiki write**.
