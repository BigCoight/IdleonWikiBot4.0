# Find by value and the catalogue

The maintainer's answers of 2026-10-06 (question round).

- **The index stores literals; the query generates the displayed forms.** One sqlite file per build, `exported/<label>/find.sqlite`. Forms are listed on the page, and a hit is listed under the first form that finds it. **Why:** a new rule needs no rebuild; storing every derived form is about 5x the entries and fixes the rules at export.
- **Handlers are indexed when `_handlers.json` exists**, and the page says when absent. **Why:** no build has one, and writing it is the `logic --markdown` step, not export.
- **Health is a row count per exported build**, absent where a build has none. Readers: wiki subject files found by scanning `core/wiki` and `core/tools` for the class name or the fact's declaration name; rules and handlers by section.
- **The Birthday Gem band is the Birthday Card roll** (maintainer). 54 does not find a Birthday Card row on 1.22 (`BirthdayCardRepo` holds 0.0133 and 0.9867); the case is open.
- **Catalogue ranking:** every query word a word of the name, then in the name, then in the description; within a rank by wiki readers, then shorter name.
