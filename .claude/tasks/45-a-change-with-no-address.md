# Task 45 — A change with no address, no colour, and nowhere to go and look

**Status: ready.** Ordered after Task 43, which produced the pages this is
measured on.

The maintainer, 2026-08-30, reading `exported/1.20c/changelog/logic/Sailing.md`:
*"This changelog fails to show where these things changed, it just states that
they do."* Then: *"they all dont show where it was changed… And the changed
parts, new things in green, removed things in red, and changed in orange. Is
that possible?"* And: *"we should have a new folder, somewhere in generated that
gives me the new logic functions, new images, new sprites, whatever is new in the
patch."*

**Yes — and half the colour already works, on a path that did not fire once on
this patch.**

---

## Measured on 1.20b → 1.20c

| | |
| --- | ---: |
| logic changelog pages | 8 |
| edit bullets across them | 12 |
| **rules shown whole, in a ```diff fence** | **0** |

`changelog_render.py:172` already opens a ` ```diff ` fence for a rule shown
whole, and `diff/whole.py:MarkedLine` carries `-` for a line only the old build
has, `+` for one only the new has, and a space for one both have. **Markdown
renders those green and red today.**

**Every change on this patch went through the other path — the term bullet —
which carries neither a location nor a mark.** So the colour machinery exists,
is correct, and never ran.

## The specimen

```
### `BoatUpgCostQty`

- **Added** `cache.DNSM.SailzCR = 1 / (1 + max(0, 0.43 * Summoning("EventShopOwned", 55, 0)))`
- **Added** cache.DNSM.SailzCR, multiplicative, 9 times
  * cache.DNSM.SailzCR
```

Two things are wrong with the second bullet, and the second is worse.

**It gives a count instead of an address.** *"9 times"* tells a reader that
something happened nine times and gives them no way to check any of them.

**The count is a rendering artefact, not nine edits.** The rule has **three cost
branches**, and each is a ternary that repeats its whole product three times —
once in the condition, once in the `then`, once in the `else`. 3 × 3 = 9. **The
game added one multiplier to each of three cost formulas.** The honest sentence
is *"in all three cost branches"*; the page says nine and means three.

That is this project's oldest failure in a new place: a number that is true about
the rendering and false about the game.

## Why it is like this, and why that reason has expired

Task 26 settled it deliberately:

> *"An edit found in more than one place says so, and says only that. **Not "in
> both branches"**, which the fragment cannot support: a fragment does not know
> its neighbours."*

**That was right about the fragment and is no longer the whole picture.** Task 26
itself then built the line pairing — `changes()` pairs each changed line with the
near-identical line it rewrote, and `wrap(deep=True)` splits a rule one read to a
line. **The line diff knows exactly where every occurrence sits.** The term path
throws that away before the fragment is formed.

So the information exists. It is not reaching the page.

---

## Part A — every edit carries where it happened

**`EditLine` gains a location, and it is assembled on the structure, not in the
renderers.** Its own module says why: *"a page note is content, and building it
in each renderer is how two renderers come to say different things."*

**What "where" may say is limited by what can be proved**, and this is the whole
judgement in the task:

- **The enclosing branch, when the rule has branches** — `if …`, `elif …`, `else`
  — is derivable from the wrapped rule and is what a reader wants.
- **A line number is not an address.** The rule is re-wrapped for display, so a
  line number describes our layout rather than the game's rule, and it changes
  when the wrapping does.
- **Do not invent a location you cannot prove.** Where the enclosing structure is
  not derivable, say the count and say nothing else — which is exactly what the
  page does today, and is correct in that case.

**Collapse a count that is one edit repeated by the compiler.** Nine occurrences
across three branches of a repeated ternary is three places, not nine. If that
cannot be established for a given rule, report the occurrence count **and say it
counts occurrences**, so a reader is not told three things happened when nine
strings moved.

## Part B — colour, and what each format can actually carry

**The app**: all three colours are free. It renders HTML and already has the
tokens.

**Markdown**: a ` ```diff ` fence has **two** colours — green for `+`, red for
`-`. There is no third. A "changed" edit is a removal and an addition, which is
how a diff fence represents it anyway, so *green and red may be the honest
answer for markdown* and orange may be an app-only third state.

**The terminal**: ANSI carries all three.

**This is a question for the maintainer, with real output in front of them**, not
a call to make quietly. Show the same edit rendered every way being considered —
diff fence, HTML with three colours, and whatever is proposed for a "changed"
term in markdown.

**One format must not invent a distinction another cannot show.** If markdown
cannot say "changed", then "changed" is not a kind the structure carries; it is
two edits the app happens to draw together. Decide that on the structure, not per
renderer.

## Part C — should more rules be shown whole?

**Not scoped, but measure it and report.** Decisions 163 and 164 chose the term
path because the whole-rule fallback was a wall — 3,580 characters to find 80.
Task 26 then took `KillPerKill` from 1,828 characters on its longest line to 437.

**The wall the term path exists to avoid may no longer be a wall.** Zero rules
were shown whole on this patch, and the whole-rule path is the one that already
answers *where* by construction. Report what the 12 edits would look like as
marked blocks. **Do not change the threshold in this task** — say what it would
cost and let it be decided.

---

## Part D — somewhere to go and look at what is new

**The changelog says what changed. Nothing collects what *arrived*.**

Measured on 1.20b → 1.20c, from the patch index:

| What the patch brought | Count |
| --- | ---: |
| new assets | **79** |
| new item definitions | 3 |
| new slab items | 2 |
| new logic rule | 1 — `Thingies.Have_ban_i` |
| new companion | 1 |
| new scene | 1 |
| new sections | 0 |

To look at the 79 new pictures today, a reader reads a list of names in the
assets comparison and then goes hunting through `images/`, which holds ~15,000
files under a repository-derived layout. **The information is all present and
none of it is in one place.**

So: `generated/exported/<version>/new/`, beside that build's `repo/`, `list/`,
`ts/`, `logic/`, `images/` and `changelog/` — one capture's output in one
directory, which is decision 116's shape.

**What goes in it is derived, never re-derived.** Every one of these is already
computed by a comparison that runs anyway; this is a second view over the same
answers, **not a second implementation of them.** If it disagrees with the
changelog, the changelog is right and this is a defect.

Shape to settle in the question round, with the real 79 in front of the
maintainer — a directory of copies is browsable and duplicates bytes; a manifest
plus links is cheap and needs something to open it. **Show both.**

**Two things it must get right whichever shape wins:**

- **"New" is against the previous capture, not against everything.** Say which
  pair it is a diff of, on the page, the way the changelog states its own pair.
- **A picture with no name is still new.** 75% of the game's art has no
  repository behind it, so a `new/` that only lists named things would hide most
  of a patch's art. Show the internal name where there is no display name — it is
  unique, and it is what the game's own code calls the file.

**Sprites are a real question, not an oversight.** A new monster arrives as a
sheet, and the sheet only becomes GIFs if a grid can be derived; a new one may
sit unresolved and be one override line away. **Report new sheets and say which
of them produced animations**, rather than silently listing only the ones that
cut cleanly.

---

## Do not

- **Do not invent an address.** A wrong location is worse than a count, because a
  reader will go and look.
- **Do not report a compiler repetition as several edits**, or a count as though
  it were places.
- **Do not change what a rule says.** This is the changelog's presentation;
  `_rules.json` is archived and comparing it is what the diff does.
- Do not add a dependency for colour. The app has tokens; markdown has a diff
  fence; the terminal has ANSI.
- Do not let two renderers assemble the same sentence.

## Verification

- Re-run `changelog 1.20b 1.20c` and paste `Sailing.md` before and after.
- `new/` exists for 1.20c and holds the 79 assets, the new rule, the new item
  definitions and the new companion, and its counts match the changelog's.
- The `BoatUpgCostQty` bullet names **three branches**, or states plainly that it
  is counting occurrences.
- Every edit bullet either carries an address or says why it has none. Report the
  split across all 12.
- The three renderers agree about what kinds exist. Paste one edit in all three.
- The colour choice is the maintainer's, taken with rendered examples in front of
  them, and recorded.
- Tests, `ruff`, `mypy --strict` clean.
- **The archived `_rules.json` is byte-identical.** This task touches the report,
  not the corpus.

## If you need more

`context/decisions/app.md` — decisions 145–149 for what a changelog may say, 163
and 164 for the one-term bar and why the whole-rule fallback exists, and Task
26's entry for the `, twice` rule this revisits;
`core/diff/changelog.py` for `EditLine` and the structure the renderers read;
`core/diff/whole.py` for `MarkedLine` and the marking that already works;
`core/diff/changelog_render.py:172` for the diff fence that never fired;
`core/diff/assets.py` and `core/store/report.py` for the comparisons Part D
reads rather than repeats.
