---
task: 09
bump: patch
format: false
---
- **The developer question list now asks about what is actually blocking the port.** It did not: `index_atlas` found an index only when a repository wrote it as a literal number, and the hole repositories index through an enum -- `data[HoleOrder.BellBonusTypes.value]` -- while the sushi ones use a class attribute. So the 8 `HolesInfo` entries and 6 `Research` entries that between them block 24 repositories were absent from the list, and the repositories reading them looked as though they needed no answer at all.
- Indexes a 3.0 repository reads went from 43 to **67**, and the unidentified ones from 24 to **34**. That is the number going the right way: each new one is a question that was being missed.
- **A regeneration no longer discards hand-worked entries.** `overrides/section_indexes.toml` invites editing -- "a name you work out by hand is better than one inferred" -- and then the generator replaced the file outright. Five entries were lost that way the first time it ran after they were added. It merges now, keeping everything already there, and keeps a `note` where one is written.
- The questions themselves: 56 save-slot containers, **29 ragged indices**, and **133 unnamed columns across 39 sections** -- up from 74 in 21 when this task began, because every port since names what it can prove and leaves the rest neutral.
