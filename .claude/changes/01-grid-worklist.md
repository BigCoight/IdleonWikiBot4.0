---
task: 18
bump: minor
format: false
---
- **`python -m idleonwikibot.tools.grid_check --version <v>` shows each sprite
  sheet with the grid drawn on it and lets you type the answer.** The cells past
  the last frame are drawn in a second colour -- those are the ones that have to
  be empty for the grid to be right -- the overlay redraws as you type, a grid
  that does not divide the picture is refused with the reason, and the entry is
  written into `overrides/sprite_grids.toml` for you.
- **A grid somebody wrote down is now a vouching as well as a number.** It used
  to set the grid and then be measured against the twenty-sample envelope and
  withheld anyway, so the file could not rescue the very cuts it exists for. A
  hand-written grid is no longer re-judged -- still audited, still listed, so a
  stale entry stays visible.
- A grid of `0 x 0` means nobody has looked yet. Every sheet the audit is unsure
  about ships as a blank entry, skipped when the file is read, and the report
  counts what is left. 76 on 1.20a, worst first.
- One monster may have a grid for each of its sheets. `ghost` ships two, and
  keying on the monster alone made the second entry read as a duplicate.
- `docs/sprite-grids.md` links every sheet, gives its pixel size and the other
  grids that would divide it, and ends with a gallery of all of them.

The `format` flag was measured, not judged: 1.20a extracted and exported at
`afaa01d` in a worktree and again here, key sets identical across all 352 files.

That an override did not release its own GIFs was measured, not guessed: `ratB`
written down as 5x5 came back `overridden` and `Suspect` and stayed in the
withheld pile. Worth knowing before working down the list: of the 76, **44 have
only one grid that divides the sheet at all**, so the only question there is
whether that grid is right, and **32 are flagged on frame shape alone** -- the
weakest of the four signals, because the twenty samples the envelope comes from
are all world-6 and rift monsters and a long monster falls outside it while
being cut perfectly.
