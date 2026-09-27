# Task A98 — `MainQuests`' outer two lists do something, and have no name

**Found while doing the quest join, 2026-09-06. Numbered 98 by the architect at merge.**

`MainQuests` gives each NPC three lists. Task work on 2026-09-06 read the 1.21
bundle and established what all three are **for**, which is not the same as
knowing what to call two of them.

* **`x2`** — the dialogue indices that are main-story steps. Carried now as
  `Quest.main_story`, and named, because the game's use of it is unambiguous:
  the index draws `Qindicator2.png` and marks the journal entry with its own
  font and a `*`.
* **`x3[0]`** — the dialogue index at or past which the NPC shows
  `Qindicator6.png`. `99999` on NPCs that never run out; `20` on Picnic
  Stowaway.
* **`x1`** — a pair pushed into `DummyList3` when a conversation starts.
  `x1[1]` is passed to `setYForImage` for the marker sprite. `x1[0]` is pushed
  alongside it and nothing observed reads it further.

## Why they were left as `x1` and `x3`

A name has to say what the value *is*, and for these the honest candidates are
long: `x3[0]` is "the dialogue index past which this NPC's marker means
finished", and `x1[1]` is "how far up the marker is drawn". Both are readings of
one call site each. The project's rule is that a name comes from the game or the
wiki, and neither names these — so this task recorded the evidence in the
model's docstring and left the fields neutral rather than inventing two names
that would then look as settled as `main_story`.

## What the work is

1. **Decide whether one call site is enough evidence to name a field.** It was
   for `x2`, which three call sites agree on. `x3` has one and `x1[1]` has one.
2. If it is, name them and move them to the NPC: they describe the NPC's
   marker, not any quest, and `MainQuestRepo` exists only to hold them once
   `x2` is carried.
3. If it is not, say so in the model and put both on the developer question
   list, which already asks about columns nobody has read.

`Qindicator` sprites are `Qindicator0.png` through `Qindicator6.png`; which
number means what is itself unrecorded and would settle most of this.
