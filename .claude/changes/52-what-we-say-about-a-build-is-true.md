---
task: 52
bump: minor
format: false
renderer: true
---
- The archive says which build each capture holds. `manifest.version` never held
  a version — it held the name of the directory the extraction was written into,
  which is a label for `update` and a short hash for `capture`, `sweep` and every
  re-derivation. Renamed `extracted_as` across all 51 captures, one line each and
  no value changed. **51 of 51 resolve to a label, 0 report a hash as a version.**
- The section comparison now also reports when both manifests carry the same
  `sha256` — one build compared against itself, which reports no changes
  correctly and uselessly and which nothing else could see.
- `renderer_version` joins `format_version` in `pyproject.toml`, declared from a
  fragment's `renderer:` field. The shape counter cannot see a rewrite rule: it
  alters no exported key, so a change that moves every rule's text ships
  `format: false`. That is how a changelog came to report **247 changed rules
  against a true 20** and be believed.
- A changelog spanning a renderer change re-derives both sides itself instead of
  printing the distorted count under an advisory warning. A shape change still
  only warns, and a pair with no archived bundle still gets the three comparisons
  a rendering cannot distort.
- The sprite export is reproducible: **590 of 590 GIFs byte-identical** across two
  full runs, from 0 of 590. The transparency colour was drawn with an unseeded
  `randrange`; it is now searched for on a fixed lattice.
- **Every GIF's bytes move once, on this release.** The picture does not — 590
  GIFs and 6,768 frames are RGBA-identical to the previous output and no
  animation's frame count changed — but every file differs, so the next asset
  comparison across this boundary will show art churn that is ours and not the
  game's. Compare with `--rederive`, or expect 590 rewritten files.
- All seven slot spans have a verdict. Three are confirmed by two independent
  routes each — `FarmUpg[20..99]` Exotic Market levels, `Divinity[12..23]` the god
  each character is linked to, `Dream[2..15]` Equinox upgrade levels — one is
  proposed, and three have no save-data evidence at all and are now questions for
  the game's developer rather than guesses.
- A save-index override may name a run of slots, spelled `span = [20, 99]`, and a
  confirmed one reaches the rendered logic as
  `# walks save.FarmUpg[20..99 = Exotic Market levels]`.
- The README is a front door rather than a tour of every command. Every number is
  re-derived and every sample block pasted from a run; `docs/commands.md` is
  generated from the argument parser and linked rather than restated, so a new
  flag can no longer make the page wrong.

The GIF fix carries a constraint that was not in the brief and was found by
measuring. A transparency colour derived from the palette alone is deterministic
and gives two identical frames identical bytes — and Pillow's writer drops a
frame matching its predecessor **without adding its duration to the frame it
keeps**, so 16 of 590 animations silently lost frames, one falling from 24 to 17.
The unseeded draw had been satisfying that constraint by accident. The lattice
walk therefore starts at a point decided by the frame's ordinal.

`renderer: true` is measured rather than judged, which is what the field asks
for. Re-rendering 1.20c and comparing its `_rules.json` against the archived copy
as text: **3 of 1,069 rules differ** — `Divinity.Bonus_Minor`,
`Dreamstuff.BarFillReq` and `FarmingStuffs.ExoticBonusQTY`, the three that walk a
span which now has a name. Three is small, and it is not zero, and the counter
exists precisely because a change of this kind was assumed to be zero once
already.
