---
task: 34
bump: minor
format: true
---
- **A loop that stops early reads like one.** The compiler writes "walk until
  this stops being true" as a counted loop with the guard welded into its own
  condition and a second name shadowing the counter --
  `for (i < N and (n = i++, keep_going))`. `n` is the counter; `i` is only its
  successor. **8 rules** now read as a range with an `if … break`, and the
  statements the comma list runs each pass are kept, in order, above the break.
- **`_` is not a variable name.** It means "I am not used" to every Python
  reader, and **267 lines across 43 rules** read it after assigning it. It is
  `temp` -- named after what it is, a scratch register the compiler reuses for
  a different thing each time, and not after any one of them.
- **Negating a comparison flips it.** `if not save.Sushi[5][index] >= 0` is the
  machine's negation and nobody means it; the page says `< 0`. A compound
  condition still takes a `not`, because flipping the `<` inside `a < 1 and b`
  would claim something the game never says.
- **A constant is written out exactly.** `FarmingStuffs.NextCropChanceDENOM`
  tests `6942e-8` and the page said `t == 0.000069` -- not a tidier spelling but
  **a different comparison**. `Spelunk.AmberDenominator` returned
  `1000000000000000042420637374017961984` where the game writes `1e36`. One
  cause for all three rules: a six-decimal format that rounded anything finer
  and invented digits for anything larger.
- **An apostrophe in the game's own prose stopped eating the line.**
  `AchieveStatus(235 = Zero G Scorin')` was read as an opening quote, so every
  bracket after it went uncounted and the layout gave up.
  `ArbitraryCode.MonsterCash` was **992 characters on one line** because of it,
  and `SkillStats.AllSkillxpz` 844. Both are 86.
- **A long value breaks where the game joins it** -- at `then`, at `and` and
  `or` inside a bracket, and at the questions of a condition standing as a
  value. `RunCodeOfType.AllowUI` asks fourteen questions and printed them on one
  line of 728 characters. Lines over 120 characters after layout: **128 to 91**.
- **The page stopped claiming a write the game never makes.** `(e = D).h.X = v`
  came out as a chain, which the peephole split into a write to `e` -- and once
  the temporary resolved, into `cache.DNSM = v`, a claim that the whole cache
  had been replaced by one value. **12 rules** said it.
- **A cache probe says what the game is asking again.** Nine had drifted to
  `"K" not in cache.DNSM`, where the rule means *has this been worked out yet*.
  Probes reading `is set` / `is not set`: **45 to 80**.
- **Three new checkers, each asking a question the last one could not.**
  `against_bare` asks whether every name the game uses is still on the page.
  `against_bare_numbers` asks the same of every constant -- **0 missing of
  1,070**, and it is what found the three wrong constants above.
  `against_bare_arithmetic` counts the operators -- **13 rules of 1,070 differ
  and every one was traced** to a decision already taken, so no page adds where
  the game multiplies. `against_bare_values` **evaluates**: both sides under the
  same random values, thirty environments each. **668 rules agreed every time
  and none disagreed.** The 402 it cannot run are reported as unchecked, never
  as agreeing.

**How the `format` flag was measured.** The same capture rendered by `main` and
by this branch: the keys are identical and 54 rules changed text, of which
**15 still differ once compiler names are masked**. Those 15 cannot be compared
across the boundary without re-deriving, which is what the flag means. The other
39 are the `_` to `temp` rename being absorbed by decision 40's masking, which
is `temp\d*` joining `index\d*` in `diff.canonical.MINIFIED` and is the whole
reason a rename cannot masquerade as a change the game made.

**Left for the architect.** The release itself. `docs/unknown-indexes.md` is not
regenerated -- `tools.index_atlas` needs a 3.0 tree this machine does not have,
so the 41 slot labels this branch stopped printing will appear on its next run;
the code path is pinned by tests instead.
