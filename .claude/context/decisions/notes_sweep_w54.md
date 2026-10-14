# Notes sweep: Cargo note templates, wiki names, kept notes (W54)

Answered by the maintainer on 2026-10-14, after the survey (`.claude/scratch/W54/survey.md`).

1. **Skilling Bonus's 164 hand rows are measured here and the rest filed.** The rows the bonus code
   already holds under another stat are drawn and their notes deleted; the remainder is listed for a
   new task.
   *Reason*: drawing every row is several times the rest of the sweep; measuring first finds the rows
   already held.
2. **A name the game writes outside the table's list is drawn too.** Worship totems 1-5 come from
   `RANDOlist[10]`; totems 6 and 7, where that list holds `Tower_Defence_6/7`, take the names the
   achievements give them (`RegAchieves`: Citric Conflict, Breezy Battle); the catching nests come
   from `BugNest1`-`15`'s `Name`. Totem 8 has no game name and keeps its note.
   *Reason*: the achievements are the game's own text for those totems; a placeholder is not a name.
   Chosen over lists only.
3. **Every unread rule remark is traced fully**, through the actor and event code, until it is found
   or ruled out. A rule found becomes structured fields (the W43 rule); one ruled out stays with the
   place it was looked for.
   *Reason*: the maintainer wants as much as possible of what notes hold to come from the code.
   Chosen over one search per remark.
4. **Pictures leave the notes pages for the subjects' file mappings**: Post Office's 24, the 9
   single pictures and Worlds' 130 `img` values. A link a Worlds picture carries stays a note where
   the module cannot draw it from the row. `hide` flags stay (the wiki's choice of features).
   *Reason*: the guide's rule, a row's picture comes from its subject's file mapping. Chosen over
   moving Post Office and the singles only.

## Applied without a question (earlier decisions)

- A note rewording game text is deleted (notes_reduced_w52 decision 1): Tome "Drop Rarity", the five
  Area names, the three Killroy room names, the link-free Tome displays.
- A Cargo note value the data now covers (Talent `max`, `source`) is deleted.

## Later answer (2026-10-14)

5. **The rule remarks outside Talents are traced system by system**: each through its own system's code,
   starting from the repository that reads that system, until found or ruled out; one with no code
   expression stays with the place searched. Then the wiki changes are prepared.
   *Reason*: these remarks share no pattern, so a generic reader does not reach them; chosen over
   stopping the tracing or tracing only the numeric ones.

## Outcomes (2026-10-14, published)

- **Area display names stay the wiki's for now.** The five Area name notes (Amarok Arena, The Ol Straightaway,
  Efaunts Tomb, Castle Interior, Chillsnap Colosseum) were deleted and restored the same hour: the Worlds article
  and Constellation Locations use them as area identifiers (`AreaSection`, `Area=`, anchors), and Module:AreaMapDisplay
  failed on four. Renaming them to the game's names needs those pages moved first; asked in the report.
- **Skilling Bonus**: 13 of the 164 hand rows are rows the bonus data holds by name; the other 151 are filed for a new
  task (decision 1). The 13 were not changed: whether a notes row naming a held bonus draws the data's row is
  Module:Bonuses' behaviour, not checked in this sweep.

