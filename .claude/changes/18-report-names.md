---
task: 18
bump: patch
format: false
---
- `docs/sprite-grids.md` names the monster. Every table read `sprite-2-183.png`,
  which says nothing about what needs looking at; it now reads **Axolotl**, with
  the registration key `Pet12` beside it -- that is what an override entry is
  written against, and it survives the renames a display name goes through. The
  filename stays in a column of its own, for finding the sheet.
- The unresolved and detected tables sort by name rather than by path, and the
  printed summary names monsters too.
- Corrected a line in the report that still said the suspect GIFs are written
  either way. They have not been since they started being withheld.
