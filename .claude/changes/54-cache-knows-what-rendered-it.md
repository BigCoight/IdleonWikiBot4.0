---
task: 54
bump: patch
format: false
renderer: false
---
- The re-derivation cache is keyed on the code as well as the bundle. A cached
  entry is served only while the format and renderer versions recorded beside it
  are the ones this code writes, and an entry recording neither is rebuilt --
  nobody knows what made it, and assuming it was this code costs a reader a wrong
  number where assuming it was not costs one rebuild.
- Measured on `changelog 1.20b 1.20c`, whose cached entry was written before
  4.50.0 moved the renderer counter: **31 of 165 repositories and 109 changed
  rules with the entry served, 16 and 20 after rebuilding it.** The cache was
  reintroducing, inside the feature that removes it, the exact distortion the
  feature removes -- while printing `already re-derived, reading the cache`.
- A rejected entry now says which counter moved and that it is rebuilding, and a
  served one names the stamp it matched rather than asserting it checked.
- The cache still saves the pipeline. A second `changelog 1.20c 1.20d` over a
  current cache takes **3.2 seconds** and reports the same 1 changed repository
  and 0 changed rules as the cold run that filled it.

`format` and `renderer` are both false, measured rather than judged: the same
capture re-derived by the old code and the new gives all four artefacts
byte-identical -- `data.json` 15,789,147 bytes, `rules.json` 625,424,
`assets.json` 3,196,013, `manifest.json` 185,513. This changes which bytes are
served out of a cache, not how any of them are produced.
