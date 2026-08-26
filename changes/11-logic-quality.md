---
task: 11
bump: minor
format: false
---
- The deciphered logic reads as pseudocode in nine more ways: `X = (X + 1)` is
  `X += 1`, brackets wrapping a whole right-hand side are gone, `.length` is
  `len()`, `("" + x)` is `str(x)`, `Object.keys(x).length` is `len(x)`, `* 1`
  and `/ 1` are dropped, an `.indexOf` compared against a sentinel is `in` or
  `startswith`, and an `else:` holding nothing but an `if` is `elif`.
  380 of 1,070 rules changed; 690 came through byte-identical.
- **`DNSM` is the developer's cache, and now says so.** 2,549 sites that read
  `save.DNSM` read `cache.DNSM`, and its `hasOwnProperty` guard -- a memoisation
  check, not a property test -- reads `cache.DNSM.AtomBonCalc1 is not set`.
  Calling it `save.` claimed it was the player's own progress, which it is not.
- Engine residue is down from 276 rules to 257 of 1,070, and `has-own-property`
  is closed. Every category is printed with its count, zeros included, so a
  closed one is visibly closed rather than merely absent.
- The logic diff says how large a new function is: `RoyalG  (63 rules)` beside
  `NEW rules (10)  -- in functions that already existed`. The 73 rules that
  patch added can now be added up from what is printed.
- `logic --version` refuses to decipher a build under another build's name.
  Without `--bundle` it read whatever Steam had installed, so the morning after
  a patch it wrote the new build's rules into the old build's directory. It now
  says which bundle it read, either way.
- New: `python -m idleonwikibot.tools.logic_inputs` proposes what each rule's
  inputs are for, with evidence, into `docs/logic-inputs.md`. 1,947 inputs
  across 975 rules, all one character long; 130 index exactly one named
  container, 1,134 have nothing behind them and keep their minified names.
  Nothing is applied -- `overrides/logic_inputs.toml` is confirmed by hand.
- `logic/rewrite.py` was 729 lines and one class; it is five modules now, and
  `logic/simplify.py` gave up its statement tree, its property guards and its
  statement shorthands. Nothing in `logic/` exceeds 400 lines; the largest is
  337, from 729. None of the splits changed a character of the output.

`format: false` measured, not judged: the same bundle exported with the old code
and the new gives `_rules.json` the same rule keys and the same record keys
(`formula`, `calls`, `state`, `params`), and `_residue.json` the same
`{name: [pattern]}`. The values changed; the shape did not. `bump: minor`
because the exported text is not byte-identical and there is a new tool.

The split landed as its own commit and was verified by deciphering every rule of
the installed bundle before and after: byte-identical, twice. Every one of the
310 augmented assignments and bracket removals was then checked by rebuilding
its long form from its short form and comparing -- 310 of 310.
