---
task: 32
bump: minor
format: false
---
- Every capture carries a signpost: a file named after the version, `1.20.md`,
  beside its artefacts. The archive stays keyed by the bundle hash, so renaming
  a build still moves no archived byte -- it moves a few hundred.
- `generated/sections/` and `generated/exported/` are renamed from hashes to
  version numbers at the end of the naming pass. Each directory is identified by
  the hash in its own `_manifest.json`, never by what it is called.
- `MapDataRepo` guarded the world index and not the map index, five lines apart
  in the same loop. `MapAFKtarget` outruns `MapName` on builds older than about
  1.05 and reaching past the end raised `IndexError`, which ended an unattended
  sweep at its 28th build. It reports and skips the row now, and 18 captures
  that had 13 repositories have 136 to 139.
- 49 builds recovered from Steam and captured, `1.00` through `1.20b`: every
  manifest published between 2025-11-06 and 2026-08-25.
