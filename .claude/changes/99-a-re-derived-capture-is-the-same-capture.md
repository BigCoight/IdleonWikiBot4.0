---
task: 99
bump: patch
format: false
renderer: true
---
- Re-deriving one bundle twice gives the same four artefacts, and the suite says
  so rather than a person having checked once: two derivations of one archived
  build, in two processes at two hash seeds, byte-compared.
- One rule of 1,497 came out two ways from one bundle.
  `DungAction.SwitchActivated` names two equally worthwhile values, and which of
  them took `_value` rather than `_value2` followed the order a set of strings
  happened to yield -- which Python reseeds in every process. The pick is now
  the rule's own text, so it is the same in every run.
- Two runs can no longer build one cache entry into one directory. A run builds
  beside the entry and takes its name by rename once it is whole, so what a
  reader is served is one run's work or the other's and never two files of each.
- `archive rederived` lists what a run that died left behind, which is not an
  entry and is served to nobody.

`renderer` and `format` were both measured by re-deriving 1.20d from its
archived bundle with this branch and with `main`, and hashing the artefacts.
`data.json` (`faa4131d0778...`, 24,582,219 bytes) and `assets.json`
(`c3e37fa0274d...`) are byte-identical across the change, so `format` is false.
`rules.json` is not: `main` wrote `c40b7402a0f6...` from that bundle in one
process and `0bf149e0e580...` in another, and this branch writes
`0bf149e0e580...` in both -- so `renderer` is true, and every capture stamped
renderer 5 was written by whichever of the two its own run happened to be.
Across ten processes deciphering the same corpus, `main`'s two answers came five
seeds each, and the two differed in that one rule alone, with every key and the
order of the keys identical.

`manifest.json` differs by one field, `source`, which is the absolute path the
bundle was read from; the two checkouts are in different directories. Nothing
compares that field, and it is written up as residue.

`simplify_hoists._repeated_reads` -- the suspect both findings named -- was
measured deterministic across the same ten processes and is untouched. Its sort
is not a total order, but its input is a list built from a dict built from a
list and Python's sort is stable.
