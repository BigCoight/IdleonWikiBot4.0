---
task: architect
bump: patch
format: false
---
- **The changelog previews things that are not pictures.** Of 30 redrawn assets
  on 1.20b → 1.20c, **11 are not images** — 6 fonts and 5 `.mbs` — and all 11
  are queued for an `<img>` preview that renders *"not decodable yet (archived as
  gzip -- Task 14)"*.
- That message is wrong three times: **Task 14 does not exist** (absorbed into 16
  by decision 86), the stated reason is not the reason (`_viewable` fails because
  they are not pictures), and *"yet"* promises a fix that is not coming.
- **And it loses news.** `scene-3.mbs` and `scene-78.mbs` changed in 1.20c — two
  maps changed — shown as two broken image slots. A change in `resources.mbs` is
  how a monster's sheet mapping moves, and that too was rendered as a failure.
- Task 51 also gains click-to-zoom on a redrawn image, in the app, with no
  lightbox dependency. It is M → L at six parts.
