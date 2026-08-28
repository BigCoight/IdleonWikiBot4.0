---
task: 33
bump: minor
# 147 rules render differently across this boundary -- the layout, the
# counters, the ladders, the membership tests and the named reads. Decision
# 96's mechanism: the reader is warned rather than left to read a reformat
# as a change the game made.
format: true
---
- **Every rule this project shows now goes through one layout.** The 1,070 rule
  pages, the app's rule browser and the changelog block used three different
  renderers, and the pages had the worst of it: the longest line on a rule page
  was **3,552 characters** and the rule browser printed the formula raw. One
  read of the game to a line, with the width as a backstop. Rules with a line
  over 120 characters: **329 to 155**, median longest line 76 to 65.
- The compiler's associativity brackets are gone from a shown rule. `A + B + C`
  is written `A + (B + (C))`, so a 21-bonus sum arrived with 21 closing brackets
  stacked on its last line. The sum's own bracket stays -- `1 + (A + B)/100` is
  not `1 + A + B/100`.
- A bracket that opens on a line now closes on a line, and a call's arguments
  break at the comma. 55 lines across the archive had a bracket closing
  somewhere invisible.
- **Nothing the layout does changes what a rule says**, and that is measured:
  of 1.20b's 1,070 rules, 653 are a single expression and **all 653 parse to the
  same expression afterwards**. `ResearchStuff.ResearchEXPmulti` and
  `Minehead.CurrencyGain` were then read against the game's own bytecode token
  by token.
- **A data page says a repeated finding once.** `SlabItemSortRepo` reported
  1,514 changed rows and every one was `Order` rising by 1, 4, 5, 13 or 14 --
  fourteen insertions shifting every later item. `ItemRepo` was 1,509 of 1,518.
  Ten rows before a shift collapses, one line per constant, and the rows that
  changed for another reason are still listed. `ItemRepo` **820 lines to 127**,
  `SlabItemSortRepo` **818 to 82**.
- `AssetRepo` stops restating the assets comparison. 157 of its 171 changed rows
  were a picture's byte length, and all 157 are among the 175 that comparison
  reports as redrawn -- which finds 18 more, art repainted at the same size.
  Declared on the model, counted on the page, and the reader is told where they
  are reported.
- Three small ones on the logic side: `Talent(1, 237 = PIT O' PAGES)` no longer
  has a space in the apostrophe, `getbonus2(1, 238, -1)` no longer splits the
  minus from its number, and a bare `round` with its brackets cut off is no
  longer reported as a term.
- Change lines in the logic changelog carrying more than one term: **6 of 129 to
  4 of 144**.

`format` measured, not judged: regenerating 1.20b's logic and refreshing
`exported/latest/` changes **56 markdown pages and nothing else** --
`_rules.json`, `repo/`, `list/` and `ts/` are all byte-identical, which is the
boundary decision 52 draws.
- **A loop counter is called `index`.** The compiler numbers its locals with
  whatever letter is free, so the corpus was full of `for s in range(9)` and,
  worse, `for _ in range(5)` -- which says "I am not used" to every Python
  reader while the body goes on to use it. A counter over a range is an index,
  which is the one name in this package that comes from the code rather than
  from a guess. **129 rules**; the other 34 keep their letter because something
  after the loop still reads it.
- **A ladder of three arms or more is written out.** `Minehead.Button_uHave`
  chained 59 `?:` arms into a single line of **2,568 characters**; it is 118
  short branches now, longest line 204. **90 rules.** A choice between two
  values is still shown as one value.
- **An or-chain of equality tests is one question.** `Summoning.VaultUpgBonus`
  asked `t == 32 or t == 1 or ...` thirty times and now asks `t in (32, 1, ...)`
  once, keeping the game's order and its own duplicate `999`. **13 rules**, and
  the three chains left are refused because an arm of each asks something else.
- **A read spelled seventeen times gets a name.** `WeeklyBoss.TaskQTY` answered
  17 of its 26 questions with the same 87 characters and a different final
  index. Named once at the top after the container it reads --
  `PlayerDATABASE_entry` -- each branch is now `return PlayerDATABASE_entry.Lv0[1]`.
  **13 rules.**
- **A label that names five slots names none of them.** `WeeklyBoss.TaskQTY`
  reads `MapDetails` at 1, 53, 116, 158 and 205, and all five came out labelled
  `TaskQTY`. **41 labels across 12 rules** are gone from the pages, and the
  slots are asked about in `docs/unknown-indexes.md` instead.
- **Seventeen rules were being cut in half.** A comma list inside a condition
  was rendered as statements, putting a newline inside the condition's own
  brackets -- `for (i < round(...) and (n = i++` on one line and
  `save.Sushi[5][n] >= 0)):` on the next, neither of them balanced, neither of
  them anything a reader or a later pass could parse. **Unbalanced lines: 34 to
  0.**
- **One spelling for a condition.** `WeeklyBoss.TaskQTY` asked the same question
  26 times and bracketed it for the first 17, because a real `if` arrives
  unbracketed and a ternary arrives wrapped. **172 bracketed conditions, none
  left.** That exposed a bug in the comparison itself: `unbracketed` deleted the
  bracket character and welded its neighbours, so ten rules differing by exactly
  one bracket were reported as changed -- inside the function whose purpose is
  that they compare equal.
- **Nothing above drops anything the game does, and it is measured.** Every
  `_customBlock_` call, `getGameAttribute` read and string literal is taken off
  each branch's own parse tree and looked for in that branch's rendered text:
  **0 missing of each, across all 1,070 rules.**
- Rules with a line over 120 characters after layout: **171 to 129**.
