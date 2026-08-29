---
task: 38
bump: minor
format: false
---
- `harness/` runs the game's own compiled functions in Node, over a real cloud
  save, with no game running and no account involved. **237 rule functions
  reachable**, against the 57 the deciphered corpus covers.
- One line is spliced into the bundle -- an `eval` accessor -- and where it goes
  is found by the parser: the nearest enclosing function that *declares* the
  object a rule function hangs on.
- `python -m idleonwikibot.tools.harness_oracle` validates the harness against
  431 answers recorded from a live client. **130 of 353 reproduce one exactly**;
  the other four outcomes are counted and named rather than hidden.
- The developer's caches are warmed by running the batch twice, so the game's own
  rules fill them from the save. Nothing here writes a cache.
- `python -m idleonwikibot.tools.rules_against_the_game` puts our deciphered
  rules against the game's own functions over one real save: **1,527 agree, 14
  differ across 5 rules**, 337 rules compared. The first real test the corpus
  has had.
- Two fidelity defects found by it, both in the evaluator: `asNumber` belongs in
  the arithmetic and not in the read (`Holes.BuildCost` returned 50 where the
  game returned 6), and `==` is JavaScript's rather than Python's. The
  page-against-bundle check is unchanged at 865 of 1,070, zero disagreements.
- The CDP route the brief was built on was written and deleted: the handle it
  needs (`__idleon_cheats__`) appears zero times in the shipped bundle, and a
  live client cannot be put in the suite. `websocket-client` came and went with
  it; the dependency set is four again.
