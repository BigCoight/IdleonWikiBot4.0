# Decipher the screen and event handlers into the logic export

## Measured (1.22, 2026-09-29)

The logic export deciphers the rule functions (`_customBlock_*` dispatch
branches). The bundle reads the game's tables far more widely:

| | Bundle | Logic export |
| --- | ---: | ---: |
| Distinct (section, literal column) pairs read | 650 | 219 |
| Read sites | 2,138 | 406 |

Of the 2,138 read sites, 553 are in rule functions and 1,585 are in `_event_*`
(screen draw and click handlers, 1,069), `_customEvent_*` (purchases, drops,
trials, 260) and `init` / `update` / `draw` (256). **431 of the 650 pairs (66%)
are read only outside the rule functions.**

Task 8 named 89 placeholder columns from the game's code; at least 56 of them
could be proven only by reading that code in the raw bundle -- a shop's purchase
check, the worship trial's start, a companion's sprite placement -- because no
deciphered rule reads the column.

## What to build

A pass that renders the event handlers readably, the way the rule functions are,
so that the question "what does the game do with this column" is answered from
the export rather than from the minified bundle. Scope and form to be settled in
its question round: which handlers (all, or those that read `CustomLists`), and
whether they join the rule browser or stand beside it.
