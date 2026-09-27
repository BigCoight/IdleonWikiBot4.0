# Task A49 — Make the logic output easier to read

**Status: ready.** Touches `core/logic/markdown.py`,
`core/diff/changelog_render.py`, `core/app/templates/` and
`core/logic/simplify.py`. Overlaps Task A48 only in living under `core/`; they
must not run at once, but either order is fine.

The maintainer, 2026-08-30: *"I think we also need colour/syntax highlighting in
the logic output. Since its pythonlike surely that would work?"*

And, reading `AFKcode.md`: *"`floor(save.AnvilPAselect[index])` appears so many
times. Lets try refactor out a variable."*

**Mostly yes on the first, and the second is a mechanism that already exists and
refuses this case for a reason that is half right.**

---

# Part One — colour

## Measured on 1.20c, 1,069 rules and 5,971 rendered lines

| | |
| --- | ---: |
| rules that parse as real Python | **541 of 1,069** |
| rules that do not | 528 |

**That number is not the bar, and it is worth being clear why.** A syntax
highlighter is a **lexer**, not a parser — Pygments, highlight.js and GitHub's
Linguist all tokenise and none of them requires the input to parse. So the
question is not "is it Python" but "how much of it lexes like Python", and that
is much better:

| Construct that is not Python | Lines of 5,971 |
| --- | ---: |
| `then` — decision 62's inline ternary | **354** |
| `[71 ?Dungeon XP]` — a proposal, `--with-proposals` only | 151 |
| `[71 = Dungeon XP]` — a confirmed index annotation | 93 |
| `is set` / `is not set` — decision 65's cache probe | 80 |
| `save.TowerInfo[9..17]` — a resolved span | 12 |
| `…` — a collapsed run | 7 |

**About 530 lines in 5,971 carry one, and the proposals are not in default
output at all.** Meanwhile **24% of identifier tokens are Python keywords or
builtins** — `if`, `elif`, `else`, `for`, `in`, `return`, `and`, `or`, `not`,
`while`, `break`, `len`, `max`, `min`, `round`, `floor`, `pow`, `str`.

A Python lexer colours all of those, plus every string, number and comment,
correctly, everywhere. **`then` is the one visible gap**, and it is deliberate:
decision 62 keeps the inline ternary because *"it reads left to right in the
order a person thinks it"* and **the audience is wiki readers, not Python
programmers**.

> **Do not change the rendered language to suit a highlighter.** That inverts
> which of the two is serving the reader.

---

## Three surfaces, three different answers

### 1. Every surface uses our engine — the fence question is closed

**The maintainer reads these locally**, so the one argument for a
` ```python ` fence — that GitHub highlights fences server-side while it strips
the `<span style>` our engine emits — does not apply. **No fence anywhere.** One
engine across the rule pages, the changelog and the app, one set of kinds, and
nothing that can drift.

### 2. Our own colour engine — settled, and smaller than it sounds

**The maintainer, 2026-08-30: *"can we have our own custom colour engine?"* Yes,
and it is the only option that gives colour and the marking together.**

Task A45 moved the changelog to a `<pre>` **because a fence renders no emphasis**,
and the emphasis is the content: removed struck through, new bold, changed
italic. A ` ```python ` fence would colour the code and **silently destroy every
mark**. Spans inside a `<pre>` can carry both. A borrowed highlighter cannot,
because it would own the markup.

**And it does not start from nothing.** `core/logic/tokens.py` already exists,
**six modules import it**, and its own docstring says what it was left room for:

> *"Self-contained on purpose: a term-level view of a **single** rule (outside a
> diff, in a rule browser) would want exactly this and nothing else in
> `diff.logic`."*

**A rule browser wanting a term-level view is a highlighter.** The module was
written with this in mind.

Tested against the awkward constructs, `TOKEN` already separates the four things
any highlighter colours, and gets the project-specific ones right too:

```
if save.AnvilPAselect[index] != -1 and floor(x) > 50:
  -> ['if', 'save.AnvilPAselect', '[', 'index', ']', '!=', '-', '1',
      'and', 'floor', '(', 'x', ')', '>', '50', ':']

return if t >= 70 then round(0.6) else 1
  -> ['return', 'if', 't', '>=', '70', 'then', 'round', '(', '0.6', ')', 'else', '1']

x = "GODSHARD_SET" + str(save.UserInfo[0])
  -> ['x', '=', '"GODSHARD_SET"', '+', 'str', '(', 'save.UserInfo', '[', '0', ']', ')']
```

**A dotted container path comes out as one token**, which is exactly what wants
colouring as a unit. A quoted string comes out whole. `then` is a token, so
unlike a Python lexer this can colour it.

**So the work is a `kind` per token, not a tokeniser.** The kinds this project
actually has:

**The three data roots are three colours, not one** (maintainer, 2026-08-30).
That is decision 65 made visible: it exists because calling the cache `save.` was
*"technically correct and actually wrong"*, and one colour would put the player's
state, the developer's scratch and the game's shipped tables in the same bucket.
Measured on `AtomCollider.AtomBonuses`: **14 cache, 6 save, 1 table** — which says
what the rule *is* before a line of it is read.

| Kind | Examples |
| --- | --- |
| keyword | `if` `elif` `else` `for` `in` `range` `return` `and` `or` `not` `while` `break` |
| **this project's own** | `then`, and `is set` / `is not set` as a phrase |
| **a name this project invented** | `RANDOlist_entry` · `index` |
| **the player's save** | `save.` |
| **the developer's cache** | `cache.` |
| **a shipped table** | `CustomLists.` `CustomMaps.` |
| call | a name immediately before `(` |
| number, string, operator, punctuation | already separated |
| **annotation** | `[71 = Dungeon XP]`, `[71 ?Dungeon XP]` — inside a subscript |
| **span** | `[9..17]` |

**One classifier, three renderers.** Markdown spans, the app's HTML, and ANSI for
the terminal all consume the same kinds. Decision 150 already learned this the
hard way — `canonical.mask` is one function reached by three paths, and *"the
whole-rule path proved it by being built afterwards and inheriting nothing."*
**Two classifiers would disagree about what a token is, and the disagreement
would be invisible.**

### A colour for the names we invent

**The maintainer, 2026-08-30, reading `Breeding.BaseBreedChance`.** Its first
line is

```
RANDOlist_entry = CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
```

and `RANDOlist_entry` currently renders in the same colour as `i` and `s` — **but
those are the game's own parameter slots and this one is ours.** It is the same
distinction `then` and `is not set` already get, and it is not small:

| Name this project invents | Sites |
| --- | ---: |
| hoisted locals, `*_entry` (Task A33) | **131** |
| loop counters renamed to `index` (Task A33) | **560** |

**691 sites currently indistinguishable from the game's own names.**

## Can the invented name be better? For 2 of 20, without inferring anything.

The maintainer asked, and suspected it might be doing too much. Measured over
every hoisted local in the corpus:

| Of the 20 hoists | |
| --- | ---: |
| the read carries a **confirmed** `[N = Name]` | **2** |
| the read carries only a **proposal** `[… ?name]` | **9** |
| the read carries no name at all | 9 |

**The 2 are free, and not inference at all.** `BaseBreedChance`'s read *says*
`[54 = BaseBreedChance]` — the atlas confirmed that slot, and the hoist throws
the name away and falls back to the container. Using a name already written in
the line it is hoisting is reading, not guessing. (`Holes.MonumentROGbonuses` is
the other.)

**The 9 proposals must not be used, and this is the trap.** Turning
`CustomLists.DreamUpg[floor(?dreamUpg)][2]` into a local called `dreamUpg`
**launders a proposal into something that looks confirmed.** The `?` is the
entire marking that says nobody has agreed to this name, and a variable name has
nowhere to put it. That is decision 22 exactly, in a new place.

**The last 9 have nothing better available**, and the container name stands.

**So: yes for 2, no for 18** — and the rule is *"a confirmed name may be
borrowed; a proposed one may not."*

### The three defects, and what was decided about each

Measured on a prototype run over `AtomCollider.AtomBonuses`:

**Three were put up as defects and one of them was.** The other two were the
architect's taste rather than errors, and the maintainer settled all three.

| | Decision |
| --- | --- |
| **`is not set` splits into keyword, keyword, ours** | **Fix it.** One idea — decision 65's cache-miss probe — so one phrase in one colour. **This is the only real defect of the three.** |
| **A comment's inner span is the same grey as its words** | **Leave it.** *"The comment lines are fine as they are."* |
| **`[134 ?Days since…]` renders as number, marker, words** | **Leave it — it is correct.** *"I actually like the ?blah colour."* The slot number, the unconfirmed marker and the proposed name **are** three different things, and rendering them as one would say less. |

**A `cache.` read and a `cache.` write are the same colour.** Offered and
declined: *"leave the cache colours."* Colouring by position rather than by kind
is a different idea and does not enter here.

### What to get right

- **Do not re-tokenise where the renderer already knows.** The rule pages render
  from a live decipherer that has the parse tree; the changelog renders from
  archived text and can only tokenise. Where both routes exist, they must agree
  — and the cheapest way to guarantee that is that both classify the same tokens.
- **`9..17` splits into `9`, `.`, `.`, `17` today.** A span is one thing to a
  reader; fix it in `TOKEN` or handle it in the classifier, and say which.
- **A kind it cannot name is not coloured.** An unrecognised token renders plain,
  never guessed at — decision 22, applied to a colour.
- **The theme is the app's existing tokens.** `--ink --dim --accent --warn` and
  the rest are already there and already follow the OS light/dark setting; a
  second palette would drift from the first.
- **Colour must survive being stripped.** In markdown the `<span style>` dies on
  GitHub, so the emphasis carries the marking on its own. **A highlight that only
  exists as colour is invisible to a colour-blind reader too**, so nothing may
  depend on hue alone to be understood.

### 3. The app — the same kinds, drawn in HTML, and the only one that links

`templates/rules.html` renders `<pre>${esc(r.formula)}</pre>`: escaped plain
text. It consumes the same classifier and can carry highlighting and marking at
once.

**And it is the only surface where a token can be clicked.** The maintainer:
*"I'd like these clickable, at least the custom lists, and then it takes us to
that repo. That might have to be on the app only."* It does — a markdown link
could only point at a `.json` file, which is not a page anybody wants to land on.

Measured, and it is worth doing:

| | |
| --- | ---: |
| distinct `CustomLists`/`CustomMaps` names in the corpus | **84** |
| reference sites | 571 |
| names that reach a repository | **76 of 84** |
| **sites that would become links** | **553 of 571 — 96%** |

**Read the mapping off `app/crossref.py`, do not rebuild it.** That module
already links a repository to the rules that read its section, and this is the
same mapping in the other direction. Its own docstring is the rule:

> *"Nothing here re-derives that mapping; it is read straight off data the
> pipeline already produces, so this stays a cross-reference rather than a second
> implementation of either side."*

**A section is not always one repository, and that is the design question.**
`CustomLists.Research` is read by three (`ButtonTaskRepo`, `SushiRepo`,
`SushiStationUpgradeRepo`) and `RANDOlist` by two. **Picking one arbitrarily is
decision 22 wearing a hyperlink.** Propose a destination that is always correct —
a section-filtered data view listing the repositories that read it is the obvious
candidate, and it degrades to a single row where there is only one.

**The 8 names no repository reads get no link**, and that is the honest answer
rather than a dead one. They are Task A47's subject.

**`save.` and `cache.` are deliberately not linked in this task.** A save slot's
destination would be the atlas, where almost nothing is confirmed; the cache has
no destination at all. *"At least the custom lists"* is the scope, and widening
it is a separate ask.

`templates/rules.html` renders `<pre>${esc(r.formula)}</pre>`: escaped plain
text. It consumes the same classifier and can carry highlighting and marking at
once, which is what makes it the best of the three surfaces rather than the
worst.

---

# Part Two — a read spelled thirteen times

`AFKcode.AnvilPA` spells `floor(save.AnvilPAselect[index])` **13 times**, all
inside one loop body. It is the slot selector — *which anvil production is in
slot `index`* — and it is constant for the iteration.

## Checked across all 57 logic files, not one

| | |
| --- | ---: |
| units repeated 3+ times in one rule | **250** |
| logic files affected | **40 of 57** |
| characters spent on repetition | **39,500** |
| of those units, in a rule containing a loop | **86** |

Worst by characters spent, every one of them below today's threshold:

| Chars | | Read | Rule |
| ---: | --- | --- | --- |
| 799 | 17 × 47 | `save.UserInfo[0]` | `ArbitraryCode.AddChatMessage` |
| 759 | 33 × 23 | `cache.DNSM.SailzArtiBonusL[index]` | `Sailing.ArtifactBonus` |
| 663 | 17 × 39 | `save.DummyList[2]` | `ArbitraryCode.ChangeExistingPlayer` |
| 512 | 32 × 16 | `floor(save.AnvilPAselect[index])` | `AFKcode.AnvilPA` |
| 500 | 20 × 25 | `save.AnvilPAstats[2]` | `RunCodeOfType.Costs2TypeAnvilPA` |

## The mechanism exists. Three things stop it firing.

`logic/simplify.py:_name_repeats` already does this — Task A33 built it, and
`WeeklyBoss.TaskQTY` gets `PlayerDATABASE_entry` out of it.

**1. The threshold is on the read's length, not on what repeating it costs.**

```python
_LONG_READ = 40   # "below 40 characters the read is shorter than most names for it"
_REPEATS = 3
```

That reasoning is true of **one** occurrence and false of forty-seven.
`save.UserInfo[0]` is 17 characters and spends 799. **197 of the 233 repeated
reads in the corpus are below the threshold**, and they are where the repetition
actually is. The rule wants to be about **characters saved** — length × repeats,
less the name — not length alone.

**2. It will only lift to the top of the rule, and the code says so.**

> *"Two of the rules that look like candidates are inside loops —
> `save.Sailing[3][floor(cache.DNSM.SailzDN + index)]` is a different slot every
> time round — so a name lifted above the loop would be one value standing for
> many."*

**That reasoning is correct and the conclusion is too narrow.** Lifting *above*
the loop would indeed be wrong. Lifting into the **loop body** is not: within one
iteration `index` is fixed, and the read is the same read every time it is
spelled. The pass only ever considered the top of the rule, so **86 of the 250
are refused by a guard that was never asked the right question.**

**3. The unit it counts is the read, not the read plus its pure call.**
`_container_reads` finds `save.AnvilPAselect[index]` and never
`floor(save.AnvilPAselect[index])` — so even if it fired, it would hoist the
inner 24 characters and leave `floor(...)` spelled 13 times. `floor`, `round`,
`str` are already in `PURE_CALLS`; the unit should be able to include one.

## What must not change

**The two guards are why this is safe, and they stay:**

- **Nothing may be lifted across a write to its container.** A container written
  at or above the read means the read before and the read after are different
  values.
- **Nothing may be lifted across an assignment to any name it mentions.** This is
  what a loop-body hoist has to satisfy *within the body*, not merely at the top
  of the rule — and if the body assigns `index`, it is refused there too.

**The name is what the read is made of, never what it means.** Task A33 settled
this: `PlayerDATABASE_entry`, not `chosen` or `this_player`, because those are
guesses about meaning — decision 22. And **not the last container the subscript
consults on the way**, which names something else entirely.

**A hoist changes `_rules.json`**, so unlike Part One this half moves the logic
diff's baseline. Say by how many rules, and confirm the change is a rewrite and
not a value change — `tools/checks/against_bare` reports 0 missing of each kind
across all 1,070 rules, and it must still.

---

## Do not

- **Do not hoist across a container write or an assignment to a name the read
  mentions.** Those two guards are the whole of why this is safe.
- **Do not name a read after what it means.** After what it is made of.
- **Do not change the rendered pseudocode to make it valid Python.** `then`,
  `is not set` and the index annotations are settled by decisions 62, 65 and 21,
  and each was chosen for the reader.
- **Do not lose the changelog's marking to gain colour.**
- Do not add a dependency without asking — including a highlighter.
- Do not change `_rules.json`. It is archived, `logic-diff` compares it, and this
  is presentation.
- Do not colour by regular expression over rendered text where a token type is
  what you mean. If a tokeniser is written, it is a tokeniser.

## Verification

- **Part One changes no rule text.** `_rules.json` byte-identical for the
  highlighting half, and the archived copies untouched throughout.
- **Part Two does change it**: say how many rules, and paste
  `tools/checks/against_bare` still reporting **0 missing** of each kind across
  all 1,070.
- Paste `AFKcode.AnvilPA` before and after, and the corpus totals: units still
  repeated 3+ times, and characters spent, against 250 and 39,500.
- Paste a rule page rendered before and after, and say what the highlighter does
  to `then`, to `[71 = Dungeon XP]` and to a span.
- Paste a changelog page under whichever option won, and **show the marking still
  present** — all three states, in a renderer with no colour.
- The app view renders and matches whichever the markdown does about kinds.
- Tests, `ruff`, `mypy --strict` clean.

## If you need more

`context/decisions/logic.md` — decision 39 for the Python-like target and 62 for
why the ternary stays; 65 for `is not set`; 21 for the index annotations;
`context/decisions/app.md` for Task A45's marking and why a `<pre>` rather than a
fence; `core/logic/markdown.py`, `core/diff/changelog_render.py` and
`core/app/templates/rules.html` for the three surfaces.
