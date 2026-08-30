---
task: 45
bump: minor
format: false
---
- **The rule is the address.** Every changed rule now prints under its edit
  bullets with the changed parts marked where they sit, folded in a `<details>`.
  **23 of 23 edit bullets on 1.20b → 1.20c carry an address**; none did before.
- The marks go on the text, not down a gutter: **removed struck through, new
  bold, changed italic**, with colour added as a `<span style>` the emphasis
  survives without. GitHub strips `style` and keeps the tags, so nothing is ever
  invisible in any renderer. Spans are cut from the original strings by character
  offset, so the text is the build's own spacing.
- A `<pre>` block and **not** a fence. A fence renders no emphasis, and outside
  one a rule's own characters — `Have_ban_i`, `"GODSHARD_SET"`,
  `save.OptionsListAccount[484]` — are markdown syntax.
- **`9 times` became `in 9 places`, counted off the marking.** The number and the
  marks a reader counts are one computation. `BoatUpgCostQty` has three cost
  branches and a ternary the compiler writes three times; nine cannot be
  collapsed to three by counting anything structural, because the third branch is
  shaped differently — so the count says places and the rule shows all nine.
  Where the marking has no run that is the fragment, **no count is printed**.
- One path where there were two. The `MarkedLine` gutter and its ```` ```diff ````
  fence fired **zero** times on this patch and are gone.
- The app's template rendered no `edit.beneath` at all, so a branch edit showed
  its reading and dropped its reads while the other two renderers showed them.
  All three now agree, and the sentence they print is assembled once.
- **`exported/<version>/new/`** — what a patch brought, read off the four
  comparisons that already ran rather than computed again. 1.20c: 79 pieces of
  art (**73 with no display name**, shown by internal name), 1 logic rule, 1
  companion, 3 item definitions, 2 slab items, 0 new sections. Sprite sheets are
  answered even when the answer is none.
- The art is copied in and **not published**, on the maintainer's call:
  `latest/`'s own copy already skips any folder called `images`, and `.gitignore`
  now says so too. `index.md` and `new.json` travel with every name, count and
  size.
- **Two defects Task 43 found are fixed.** Bare `logic` resolved the installed
  build instead of the newest capture and then hunted `sections/<hash>`; its
  error suggested a command that would have made that permanent. And
  `sections-diff 1.20b 1.20c` printed `1.20a -> 1.20c`, reading its labels out of
  the manifest's provenance. A manifest recording a version that is not its own
  label now says so on the report — `sections/1.20a/` records itself as a bundle
  hash, and nothing else would have told anybody.
- **`format: false`, measured not judged.** Nothing under `models/`, `repos/` or
  `core/export/` was touched, and the archived `_rules.json` on both sides of the
  pair is byte-identical — `archive/` is committed and `git status` is clean.
