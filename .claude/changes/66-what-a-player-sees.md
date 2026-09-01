---
task: 66
bump: minor
format: false
renderer: false
---
- A map picture can be drawn **for a named player**, from their own save.
  `map_picture --save outside_data/saves/latest.json` answers the questions a
  map's `init` asks before it takes an actor out, so the picture shows what that
  player sees rather than everything the map holds. Of the **51 actors a map
  hides conditionally: 20 are removed for this save, 18 kept, 12 the save cannot
  answer, and 1 asks a question nothing here can read.**
- Every one of them is named on the page with the question and the answer --
  `Scenery 2: drawn; the map would remove it when 0 == OptionsListAccount[249]` --
  so a reader whose own game differs can see what was asked rather than guess.
- **The event comes from the build, not from a save.** A build names its own
  event and when it stops -- 1.20d ships `CropFun`, ending 2026-09-21 -- as
  literals compiled in, and **a build that names an event is a build made
  for it**, so the question is answered without a server or an account.
- With the event running, a map draws **the event's own ground**:
  `GrasslandaTown` is autumn with its event signs rather than green with its
  level signs. The bundle names two maps that have a variant and exactly two
  ship, so the rule and the art agree.
- Without a save nothing changes: every conditional removal is drawn, as before,
  and the page says nothing was read to answer it. The event is still answered,
  because it never depended on the account.

The questions are read as **values and comparisons, not as text**. A guard is
`3 > asNumber(getGameAttribute("NPCdialogue").h.Town_Marble)`, and it is kept as
the container, the path into it, the number and how the two compare -- so
answering it is reading one slot out of a save, and nothing here has to know
what `NPCdialogue` means. Of the 32 distinct guards on removals, 31 are that
shape; the one that is not calls into the game's own blocks and is refused.

**Three answers, not two.** Removed, kept, and could not be told. A save that
does not carry a value answers *nothing* rather than *no*: "this account has not
got that far" and "the question does not hold" are different facts and only one
of them may hide an actor. Twelve of the 51 land there, mostly on whether an
event is running.

**A map can ask more than one question about the same actor**, and the actor
goes if any of them holds. Keeping only the last one -- which is what this did
first -- answers the wrong question.

**A removal outside `init` is reported and not applied.** The picture is the map
as it loads, and `GrasslandaTown` keeps its marble block through `init` while
`_event_Updating` takes it away a frame later once `_HideMarble` is set. That is
why a picture can hold something a player never sees, and the page now says so
against the six actors it happens to rather than leaving a reader to work it out
against their own screen.

`format` and `renderer` were both measured false: the questions reach the
renderer and the page, and no exported key or rule text moves.

Still not settled: the 12 the save cannot answer, most of which ask whether an
event is running -- a thing no save records, because it is the calendar rather
than the account. `NPCs 19` on `GrasslandaTown` is **not** one of these: nothing
removes it at all, and its absence from a screenshot is still unexplained.
