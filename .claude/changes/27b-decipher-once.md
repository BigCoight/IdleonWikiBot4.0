---
task: 27
bump: patch
format: false
---
- `logic --markdown` deciphered the whole corpus **twice** -- once for the pages
  and again for `_rules.json` -- while the comment above that call said
  "Deciphered once, then written three ways". Every per-run count a decipherer
  carries was therefore exactly double: the indexed-read counts Task 27 added,
  and Task 25's save-slot count, which is why `526 proposals` was recorded for a
  file holding 263. The records are now built from the rules the page loop
  already deciphered. The 60 pages, `_rules.json` and `_residue.json` are
  byte-identical before and after; only the reported numbers move, to the true
  ones.

The doubling was the visible half. The other half is that a rule was deciphered
twice for nothing, which is where the second pass over 1,070 rules went.
