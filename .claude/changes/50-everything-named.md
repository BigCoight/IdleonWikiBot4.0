---
task: 50
bump: minor
format: false
---
- Everything the game does not name now carries a verdict. **4,095 rows** across
  seven subjects -- save slots, section indexes, slot spans, rule inputs, asset
  families, dispatch functions and unread tables -- with **176 confirmed, 1,996
  proposed, 1,923 that no route reaches at all**, each of the last recording
  which routes were run and found nothing. `python -m idleonwikibot naming`.
- Coverage is measured over rows with a verdict, not rows with a name. Nothing
  was promoted: all 176 confirmations predate this work, and only `confirmed`
  binds, exactly as before.
- Confidence is derived from which *independent* routes agree, and the rule is
  written down in one place: **0.9** two independent routes agreeing, **0.7** one
  strong route, **0.4** two routes that read a row differently, **0.2** one weak
  route which names a system rather than a thing and so carries no name at all.
  A size or shape match is not a route and scores nothing.
- `overrides/` is five folders, and which one a file is in says what kind of
  claim it makes: `names/` needs evidence, `layout/` cannot have any. A file is
  addressed by its stem through one declared map, and a stem nobody declared is
  refused rather than searched for.
- `save_indexes` and `section_indexes` are folders of files, one per container or
  section -- 22 and 28. A regeneration touching `HolesInfo` now rewrites
  `HolesInfo.toml` and leaves the other 27 alone, with hand-worked entries
  surviving; 21 of the 22 save-index files are written by no code path at all.
- Every override header says whether code writes it and what a regeneration does
  to a hand edit. `versions.toml` claimed to be the only written file under
  `overrides/`; there are three, and one of them is the file whose wholesale
  regeneration lost five hand-worked entries once already.
- A review view that orders rather than lists, worst first by how many things a
  name would name times how unsure it is, with the evidence above the buttons.
  Accepting and rejecting are one row at a time and there is no shape of request
  that could carry more; a rejection keeps the name that was turned down and
  survives regeneration, so nothing proposes it twice.
- The rule browser gains a dropdown of the **57 logic functions** beside its
  search box, and the two compose: `Holes` narrows 1,069 to 102, then "well"
  narrows that to 2. "All functions" is still there and is still the default.
- `idleonwikibot/core/harness/runner.js` is committed. A blanket `*.js` written
  for the game bundles had swallowed the harness's own source, so
  `test_harness.py` failed in every fresh checkout.

**`format` measured, not judged**: `export --version 1.20c` from `main` and from
this branch produce byte-identical `repo/` (165 files), `list/` (165) and `ts/`
(381). `logic --markdown` with no flag is byte-identical over 59 of its 60 files;
the 60th is the index README, whose one sentence names `overrides/logic_ids.toml`
and now names `overrides/names/logic_ids.toml`, because the file moved. Every
rule page, `_rules.json` and `_residue.json` are unchanged, and the archived
`rules.json` for 1.20c was never touched.
