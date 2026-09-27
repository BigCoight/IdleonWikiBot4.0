# A manifest records the path it was read from

**Measured 2026-09-07** while proving task A99's `format` flag, and not caused by
it.

Re-deriving 1.20d in two checkouts of this repository gives two different
`manifest.json`, and the difference is one field:

```
"source": "C:\...\IdleonWikiBot4.0\archive\bundles\84cff975ded2.js.gz"
"source": "C:\...\wt-99\archive\bundles\84cff975ded2.js.gz"
```

Everything else in all four artefacts is byte-identical. So the invariant task A99
states -- derivation is a pure function of (bundle, pak, code version) -- is true
of `data.json`, `assets.json` and `rules.json`, and true of `manifest.json` only
within one checkout.

## Why it has not bitten

Nothing compares the field. `diff/sections.py` reads the section names, the
`sha256` and `extracted_as`, and never `source`. Task A99's standing test derives
twice from one archive, so it does not see it either.

## What to decide

The field is provenance and worth keeping in some form -- a capture that cannot
say where it came from is worse. The question is whether it should be **the path
this machine happened to hold the bundle at**, or the archive-relative name
(`bundles/84cff975ded2.js.gz`), which says the same thing and is the same in
every checkout. The second would make all four artefacts a function of the
inputs, and would let two people's re-derivations of one build be compared byte
for byte -- which nothing needs today.

It is a `format` change if taken: the shape does not move but the value does, and
every archived manifest would disagree with a re-derived one until they are
re-derived.
