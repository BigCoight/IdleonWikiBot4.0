# Task A72 — What a player sees

**Renumbered from 66 on 2026-09-02.** It was written and run as 66, which Task
66 — *The wiki gets its pages back* — already held and had released. Two tasks
under one number is decision 95's hazard, and the rename happened at merge, which
is where a number is supposed to be assigned.

Task A63 taught the renderer everything a map's own code does to its furniture,
and left one thing unanswered: **most of what a map hides, it hides for some
players and not others.** A picture drawn without answering that shows what a
map holds rather than what anybody sees, which is a different claim and a weaker
one.

**Everything below was measured on 1.20d against
`outside_data/saves/latest.json`. Re-take it; do not trust it.**

## What is being asked, with numbers

Of 675 conditional calls in the maps' `init` handlers, most are decoration — 329
sit inside loops that scatter leaves and monsters, and 284 more are loop
counters. What is left is small and decides what a map looks like:

| what the branch asks | count |
| --- | ---: |
| account options (`OptionsListAccount[249]`) | 24 |
| the actor's own value (`_RoomID`) | 19 |
| a quest or dialogue (`NPCdialogue.Town_Marble`) | 12 |
| whether an event is running | 5 |
| a saved list | 2 |

Narrowed to the calls that decide whether an actor is drawn at all: **51
conditional removals across 32 distinct guards**, and **31 of the 32 are a
comparison against a value the save carries** — `BossInfo[0][0]`,
`TowerInfo[7]`, `OptionsListAccount[433]`, `NPCdialogue.Obol_Altar`,
`QuestComplete.Krunk3`, `Sailing[3][7]`. The one that is not calls into the
game's own blocks.

## Already decided

From a question round with the maintainer:

- **The state comes from a real save**, not from an invented "everything
  unlocked" or "fresh account" player. `core.save.state` already reads one with
  the game's own key table.
- **Every gated actor is named on the page** with its condition and the answer.
  A count would leave a reader who spots a difference unable to find out why.
- **The assumption is stated on the page, not burned into the picture.**

## What this must not do

- **A save that does not carry a value answers nothing, not "no".** "This
  account has not got that far" and "the question does not hold" are different
  facts, and only one of them may hide an actor. Decision 22.
- **A guard that cannot be read is refused whole.** Half a question is not an
  answer, and a picture decided by half of one is worse than a picture that
  says it does not know.
- **A removal outside `init` is not applied.** The picture is the map as it
  loads. `GrasslandaTown` keeps its marble through `init` and `_event_Updating`
  removes it a frame later, which is why a picture can hold something a player
  never sees — say so rather than widen the rule.

## Acceptance

- `map_picture --save <path>` draws what that save's player sees, and without
  the flag nothing changes.
- **Every gated actor named** on the page, with the question and the answer, in
  three states: removed, kept, could not be told.
- The counts re-measured and reported: how many of the 51 each state holds.
- `format` and `renderer` measured, not judged.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/save/state.py` for `SaveState.read`, which takes a container and a path
and returns nothing rather than guessing. `core/extract/scene_code.py` for the
arrangement reader and the conditional-removal machinery task A63 left.
`core/tools/scenes/map_picture.py` for the page that has to say what it assumed.
