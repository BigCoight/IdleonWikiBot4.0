---
task: 49
bump: minor
format: false
---
- The rewritten logic is drawn in its kinds on every surface that shows it -- the
  written pages, the changelog, the app's rule browser and the terminal -- from
  **one classifier**, so none of them can disagree with another about what a token
  is. Measured on 1.20c, **94.4% of identifier tokens get a kind**; the rest are
  the game's own parameter letters and engine residue, and they render plain
  rather than guessed at.
- It colours the things a Python highlighter cannot: `then` on 394 lines, `is not
  set` as one phrase on 80, an index annotation split into its slot number, its
  `=` or `?` and the name, on 313. **The player's save, the developer's cache and
  a shipped table are three colours**, so a rule says what it is made of before a
  line of it is read.
- **Nothing depends on the colour.** Every kind is redundant with the words
  underneath it, two are drawn by weight and slant rather than hue, and the
  changelog's marking is untouched: stripped of every `style`, a marked rule is
  character for character what it printed before.
- The changelog now shows a change **and** what the change is made of in one
  block. The mark carries three ways -- everything unmarked steps back, the
  changed run takes a faint wash, and the line takes a coloured gutter -- because
  bold alone stops being findable once every other token has a colour.
- **A table read in the app is a link.** 591 of 609 reads across 84 names go to a
  section view listing the repositories built from that section. Ten sections have
  two or three, covering 158 reads, so the destination is the section and never
  one of its repositories; the eight names no repository is built from get no
  link, and the page says so.
- The rule pages leave the ` ``` ` fence for a `<pre>`, which is what lets a rule
  be code and highlighted at once.
- A read a rule spells over and over is named more often and in more places.
  Hoists **23 -> 62**, units still repeated three times or more **200 -> 160**,
  characters spent on repetition **30,714 -> 23,265**, across 43 of 1,069 rules.
  `AFKcode.AnvilPA` spelled `floor(save.AnvilPAselect[index])` sixteen times and
  now spells it twice.
- The threshold is **characters saved, not how long the read is**: 17-character
  `save.UserInfo[0]` spent 799 characters and was refused, while
  `save.AnvilPAstats[2]` at 25 sites clears nine characters and still is.
- A name is lifted to the top of the scope where the read is **one value**, which
  inside a loop is the body and not above it -- both guards intact, the second now
  asked about the body it lands in.
- A hoisted local takes a name its own read states: `BaseBreedChance_entry` where
  the atlas confirmed the slot, `?WishCounts_entry` where it is only proposed, and
  the container's name where the read offers nothing.

`bump: minor` rather than `patch`: the app gained a capability it did not have --
a rule's table reads are navigable into the data browser, through a route that
did not exist -- and Part Two changes the text of 43 rules. The brief's argument
for `patch` was that `_rules.json` proves this is presentation, and that is true
of Part One only: Part One leaves `_rules.json` **byte-identical** to the archived
capture (sha256 `3642d47a…`), and Part Two deliberately does not.

`format: false` measured, not judged: `_rules.json`'s keys are the same 1,069 rule
names either side, and `RuleRecord`'s shape is untouched. Only formula text moves.

`tools/checks/against_bare` reports **0 missing** of each of its three kinds
across all 1,069 rules, so nothing the game does left the page. The value check
runs 966 rules and agrees on 965; the one disagreement, `Refinery.FuelCalc`, is
byte-identical either side of this task and predates it.

Two things this gets wrong, stated because they are easy to miss. **The `SPAN`
kind never fires on real output** -- all seven span lines sit inside a comment,
and a comment is deliberately one colour throughout -- so the `TOKEN` change that
makes `9..17` a single token pays off in the diff and nowhere on the page. And
**five hoists the old pass made are now refused**, each clearing fewer characters
than its own name is long.
