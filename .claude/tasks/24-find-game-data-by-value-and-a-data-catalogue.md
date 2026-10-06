# Task 24: Find game data by value, and a data catalogue

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Depends on:**
Task 21 · **Touches:** `core/app/` (search and catalogue pages), an index built
at export, `tests/`

Part 4 of the maintainability series (21–25), scoped by the maintainer on
2026-10-06.

## What and why

Two questions cost the most time today:

1. **"Where does the game keep the value I see on screen?"** The Birthday Gem's
   54% was found by noticing `100 − 46`. The Killroy and Chip Repository
   investigations started from a number on the screen and searched the minified
   bundle by hand.
2. **"Where does X live in the bot?"** The maintainer asked where "the bonus
   repo" is stored (2026-10-05), and answering meant searching across repositories,
   models, overrides and exports.

## What to build

1. **Find by value.** One search box in the app. Give it a number, a string or an
   item name, and it searches:
   - every section cell;
   - every literal in the rendered rules and handlers;
   - every exported repository row.

   Numbers also match **as the game displays them**: a percentage of a reciprocal
   (`350` → 0.28%), `100 − x`, a ×100 scaling, and rounding to the display's
   digits. The rules are listed on the page, not hidden. Each hit links to its
   section cell, handler line or repository row.
2. **A data catalogue.** One page per repository and fact, generated from
   Task 21's declarations so it can't go stale. It shows:
   - its source (`table`, `code`, `server`, `derived`, `hand`);
   - its columns or fields, with the code that reads each (Task 11's lists);
   - its health across the archived builds;
   - which wiki subjects and pages read it;
   - its files.

   A search across names and descriptions replaces "where does X live?".

## Acceptance

- Searching 54 on 1.22 finds the Birthday Gem band. Searching 0.28 finds the
  companion weight 350. Searching "Spiritlord Horn Chain" finds its item row
  and its `UQ` fields.
- Searching "bonus" in the catalogue finds `StatBonusRepo` first, with its files
  and the wiki pages that read it.
- The index is built at export. The search answers in under a second on 1.22;
  measure it.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
