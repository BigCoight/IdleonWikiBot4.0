---
task: 88
bump: minor
format: false
renderer: false
---
- A command that needs a re-derived comparison now does the re-derivation,
  says so, and carries on. `changelog`, `update` and the app join
  `wiki-changes`; 1.21's changelog previously named its own defect, printed the
  command that fixes it, and published the distorted numbers underneath.
- `changelog --rederive` inverts to `changelog --at-the-time`, the name
  `wiki-changes` already uses, and `--rebuild` comes across with it. `update`
  takes `--at-the-time` too. Both modes are still reachable and every run says
  which of the two it answered.
- Whether a capture is behind is now one rule, `store.rederive.behind`, asked of
  what this code writes and on **both** counters. The three surfaces disagreed:
  `wiki-changes` asked the format against the current one, `changelog` compared
  the two captures' renderers to each other, and `update` and the app asked
  nothing.
- The app builds the comparison you opened, showing the reason and a live
  progress bar, and every later view of that pair is immediate. It runs the real
  `changelog` command through the app's own runner rather than the pipeline, so
  it holds the one-run-at-a-time lock and is recorded in the run log. Both the
  index and each repository page now say which of the two questions their
  numbers answer.
- A cache entry no run can serve is removed by the rule that identified it,
  **file by file and never a directory whole**, and the run says what it removed
  -- two measured rebuilds each reported `removed 1,186 files, 126.7 MB`. A link
  anywhere under an entry stops the removal rather than being followed.
- New `archive rederived`, which lists the re-derivation cache with the counters
  that made each entry, and `--prune`, which removes every superseded one
  without re-deriving anything. On 2026-09-06 the cache held **9 entries at
  1,008.8 MB, 7 of them (755.1 MB) unservable** -- at formats 6, 12 and 13
  against a current 15.
- `store/rederive.py` grew from 337 lines to 565 and holds two subjects, so the
  second one is now `store/rederived_cache.py`: what a previous re-derivation
  left on disk and whether this code can use it. **333 and 272 lines**, both
  under the cap. The new module never starts a pipeline, which is what makes it
  safe to ask from a web request.
- **Measured 2026-09-06.** One re-derivation is **144.2 s** (extracting 108.1,
  exporting 11.9, deciphering 24.1) and 124 MB; a pair is ~288 s. The same pair
  from the cache is **0.003 s**, against the 2.2-3.6 s `build_changelog` already
  spends. A second consecutive `changelog 1.20d 1.21` took **4.0 s** and both
  sides said they read the cache.

`format: false` and `renderer: false` are measured, not judged. Re-deriving
1.20d on this branch and reading main's own cache entry for it gives a
byte-identical `data.json` (24,521,985 bytes, `35915f09…`) and `assets.json`.
`manifest.json` differs by eleven bytes, which are the absolute path of the
checkout the bundle was read from.

`rules.json` differs between the two, and **not because of this branch**: three
re-derivations of 1.20d by this branch's own code produced `37a9ca3d…` twice and
`921f8584…` once, and `921f8584…` is exactly what main's entry holds. **One rule
of 1,497 is not reproducible** -- `DungAction.SwitchActivated`, where two
hoisted temporaries of equal length swap which value they take. Written up with
no number in `.claude/tasks/one-rule-in-1497-is-not-reproducible.md`.
