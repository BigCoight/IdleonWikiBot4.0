# Hat Rack page and the stations on Worlds

Answers from the maintainer, 2026-11-03.

- **Built on the Cape Vine's work, merged first.** The Cape Vine's code went into main before this work; the Hat Rack and the Cape Vine share one stand piece (`StandItem`, `StandItemRepo`), each with its own rules fact.
- **Bonus slots in both shapes.** A stand's row publishes its two slots as `bonus1_*`/`bonus2_*` fields (GameTable's formula cells) and as `bonuses` (the bonus index's slot picking); both stands are bonus index sources and systems.
- **The calculator takes what the multiplier counts:** hats deposited (page box), the companion owned or levelled, and the event upgrade, Minehead opponent and sushi each as a checkbox, every value read from the game.
- **Stations named from the game, the notes page removed** (2026-11-03): the next session's first piece. Every station on Worlds takes its name, picture and description from the game; what is a dummy or placeholder actor and what a player sees is decided from the game's data, and `Data:Worlds Notes` is removed once nothing reads it.
