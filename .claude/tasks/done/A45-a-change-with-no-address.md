# Task A45 — A change with no address, no colour, and nowhere to go and look

**Status: ready.** Ordered after Task A43, which produced the pages this is
measured on.

The maintainer, 2026-08-30, reading `exported/1.20c/changelog/logic/Sailing.md`:
*"This changelog fails to show where these things changed, it just states that
they do."* Then: *"they all dont show where it was changed… And the changed
parts, new things in green, removed things in red, and changed in orange. Is
that possible?"* And: *"we should have a new folder, somewhere in generated that
gives me the new logic functions, new images, new sprites, whatever is new in the
patch."*

**Yes. The marking scheme is settled below; the rule itself becomes the address.**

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

Task A26 settled it deliberately:

> *"An edit found in more than one place says so, and says only that. **Not "in
> both branches"**, which the fragment cannot support: a fragment does not know
> its neighbours."*

**That was right about the fragment and is no longer the whole picture.** Task A26
itself then built the line pairing — `changes()` pairs each changed line with the
near-identical line it rewrote, and `wrap(deep=True)` splits a rule one read to a
line. **The line diff knows exactly where every occurrence sits.** The term path
throws that away before the fragment is formed.

So the information exists. It is not reaching the page.

---

## Part A and B — the rule prints below the details, marked in place

**Settled with the maintainer, 2026-08-30. Implement it; the question round is
for what implementing it turns up.**

**The rule is the address.** Print the whole rule under the edit bullets with the
changed parts marked where they sit, and no bullet needs to say "in the third
branch" — the reader sees it. That dissolves the location problem rather than
solving it, and it is why this is one part and not two.

### The marking

**Not git's `+`/`-` gutter.** The maintainer, explicitly. The marks go on the
text itself, in place, so the rule still reads as the rule.

| State | Markdown | Colour |
| --- | --- | --- |
| **removed** | `~~struck through~~` | none needed |
| **new** | `**bold**` | green |
| **changed** | `_italic_` | red |

**Strikethrough carries "removed" on its own, everywhere, which is what frees the
two colours.** That was the maintainer's move and it is what makes the scheme
work in a renderer with no colour at all.

Colour is added on top with `<span style="color:…">` wrapping the emphasis:

```
* <span style="color:#2da44e">**cache.DNSM.SailzCR**</span>
```

**Belt and braces, deliberately.** `generated/exported/latest/changelog/` is
tracked and pushed, and **GitHub strips `style` attributes** — so on GitHub the
span is inert and the bold still says "new". In a local viewer, Obsidian or
MediaWiki both land. **Nothing is ever invisible in any renderer**, which is the
property being bought.

### Where it goes

Below the existing edit details, **inside a `<details>` block that starts
folded**:

```
### `BoatUpgCostQty`

- **Added** cache.DNSM.SailzCR, multiplicative

<details><summary>the whole rule</summary>

…the rule, highlights intact…

</details>
```

`BoatUpgCostQty` is about 90 lines and eight rules changed on this patch, so
printing them all open makes the page a wall. Folded, the page stays scannable
and one click gives the whole formula. `<details>` works on GitHub, and in a
plain-text read it is a section to scroll past.

**Once per rule, not once per edit.** A rule with three edits prints once with
all three marked.

### The app and the terminal

**Real colour, no `<span>`, no `<details>`.** The app has the tokens and can show
the rule open beside the details; the terminal has ANSI. **The marking is content
and lives on the structure; how it is drawn is each renderer's business** — which
is what `diff/changelog.py`'s own docstring already says.

### What this does not excuse

**The count is still wrong and still has to be fixed.** *"9 times"* on
`BoatUpgCostQty` is three branches × a ternary the compiler writes three times.
Showing the rule makes the nine visible; it does not make nine true. Collapse a
count that is one edit repeated by the compiler, or **report the number and say
it counts occurrences.**

## Part C — should more rules be shown whole?

**Not scoped, but measure it and report.** Decisions 163 and 164 chose the term
path because the whole-rule fallback was a wall — 3,580 characters to find 80.
Task A26 then took `KillPerKill` from 1,828 characters on its longest line to 437.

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

## Part E — two defects Task A43 found and was told not to fix

Both are small, both sit in the code this task is already in, and both are the
kind of thing that misleads rather than crashes.

### Bare `logic` resolves the installed build, not the newest capture

```
$ python -m idleonwikibot logic
error: No extracted sections for version '9772dd7f002f' at generated\sections\9772dd7f002f
reading …app.asar!/distBuild/static/game/N.js  (9772dd7f002f)
```

Bare `export` gets it right — *"no --version given; using the newest capture:
1.20c"* — and so do `validate`, `images` and `sprites`. **`logic` alone takes a
different route**: `resolve.bundle_for` never asks the archive when no label is
given, so it names the build by its hash and then looks for
`generated/sections/<hash>`, which nothing writes.

**Task A40's Rule 4 is implemented in five commands of six.** Make it six.

**Note what it prints, not only that it fails**: the error names a version
`9772dd7f002f` that no part of this project uses as a label, and then suggests
`extract --version 9772dd7f002f`, which would create a sections directory under
a hash and make the mess permanent. **The suggestion is worse than the error.**

### `sections-diff` reports a pair nobody typed

```
$ python -m idleonwikibot sections-diff 1.20b 1.20c
Sections: 1.20a -> 1.20c
```

It read the label out of the manifest's **provenance string** rather than using
the label it was given. The comparison itself is right — the counts match the
changelog's — **so it compares the correct pair and names the wrong one**, which
is the more dangerous of the two failures: a reader has no way to tell.

**A report names what it was asked about.** Provenance is a property of an
artefact and belongs in the provenance column, which the changelog index already
has; it is not the report's title.

**Check the other three diffs for the same thing** before assuming it is only
this one.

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
- Bare `logic` picks the newest capture and says so, like the other five.
- `sections-diff 1.20b 1.20c` says `1.20b -> 1.20c`, and you report whether the
  other three diffs had the same defect.
- The `BoatUpgCostQty` bullet names **three branches**, or states plainly that it
  is counting occurrences.
- Every edit bullet either carries an address or says why it has none. Report the
  split across all 12.
- The three renderers agree about what kinds exist. Paste one edit in all three.
- Paste `Sailing.md`'s raw markdown **and** say how it renders on GitHub, where
  the `style` attribute is stripped — the emphasis must still carry all three
  states.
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
