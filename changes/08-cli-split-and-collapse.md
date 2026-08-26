---
task: 08
bump: patch        # a refactor; exported output byte-identical
format: false      # measured -- 307 exported files identical either side
---
- **The whole codebase moved into one package, `idleonwikibot/`, and the command
  is now `python -m idleonwikibot`.** The arguments after it did not change. The
  root went from 26 entries to 13: nine top-level Python packages became one, the
  three regenerable trees grouped under `generated/`, and `archive/` stayed a
  sibling of it rather than a child, because "delete it and run two commands" and
  "the only copy there will ever be" are what the layout exists to tell apart.
  There is still no install step -- `python -m` puts the working directory on
  `sys.path` by itself, which is the whole reason this route was chosen over
  `src/` and an editable install.
- **`cli.py`, 995 lines, is twelve modules.** Sixteen commands, each registering
  its own parser and setting its own handler, with the three repeated argument
  groups and the `error:` line stated once. Every command's `--help` is
  byte-identical to the old file's except `--exported-root`, which had one
  wording on `export` and was missing from `validate`, `update`,
  `archive capture` and `images` -- all of which read that directory.
- **Every root is derived once, in `idleonwikibot/paths.py`.** Twelve modules
  each spelled out `Path(__file__).resolve().parent.parent`, and after the move
  that expression means the package in some of them and the checkout in others.
  The difference is invisible at a call site, and a root that resolves somewhere
  plausible and wrong writes a whole export into a directory nobody looks in and
  reports success.
- **`python -m idleonwikibot logic --markdown` now works when called from Python.**
  It was detected by searching `sys.argv` for the flag, because a bare
  `--markdown` and no `--markdown` both leave the value `None`. That argv belongs
  to the process, so a programmatic call wrote nothing and returned success.
- **The repository generator was emitting imports that no longer exist.** It
  builds its import lines from string literals, so the move left it writing
  `from models.base import Model` with nothing to catch it -- not the type
  checker, which does not read strings, and not the tests, which read only the
  field lines. Every import it writes is now checked against what can actually be
  imported.
- **`docs/asset-families.md` is reproducible.** Table names went into a counter
  as a set, and tie-breaking on insertion order meant string hash randomisation
  reordered the Reads column between runs of identical code over the same bundle
  -- two runs, two different documents, which is indistinguishable from the game
  having changed. Six rows moved once; no count and no proposal was affected.
- **Every module in the package is now checked to import.** `mypy --strict`
  executes nothing, so it cannot see a circular import at all: two modules that
  import each other type check perfectly and fail the moment either is run. One
  was written during this work and only found by running the tool. Tests 553 ->
  872, 298 of them one case per module.
- **One model per file, one repository per file**, restored in the five places it
  was broken. Eight dead names removed, two over-broad `except Exception` clauses
  narrowed, and the worst functions in the tree split -- `emit` 81 lines,
  `render` 76, `render_public` 73, `capture` 67, `write_report` 66,
  `diff_assets` 64, `AssetRepo.build` 63, `classify` 60. Everything over 60 lines
  is gone bar one, which carries a written reason. 43 of 1,583 functions exceed
  40 lines, 2.7% and the lowest share yet.

The `format` flag was measured, not judged: `export --version 1.19` was run with
the old code and the new, and all 307 files compare byte-identical -- 68
repositories, 27,471 rows, 19 problems either side. Extraction of 1.20 (314
files) and the logic pass over it (60 pages, 276 residue rules) are identical
too, as are `docs/still-to-port.md` and both question documents.

Four `python -m cli` references are left deliberately: three in `RELEASES.md`,
which records what was true on the day and now carries a note saying so, and one
in decision 102, which is counting the command being replaced.
