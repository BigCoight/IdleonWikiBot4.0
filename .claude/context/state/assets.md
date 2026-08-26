# Assets, catalogued and named

Measured, not estimated. Re-measure before trusting it.

## Assets, measured

`_assets.json` on 1.19, by kind:

| Kind | Count | Size |
| --- | ---: | ---: |
| IMAGE | 17,069 | 39.0 MB |
| SOUND | 408 | 12.3 MB |
| MUSIC | 44 | 38.8 MB |
| BINARY | 323 | 0.3 MB |
| TEXT | 92 | 0.2 MB |
| **Total** | **17,936** | **90.6 MB** |

Images deduplicated by content hash: **16,232 distinct blobs, 38.6 MB** — 837 of
the 17,069 are byte-identical to another. Of the image bulk, `assets/data` is
16,122 files and 28.9 MB, `assets/graphics/1x` is 946 files and 10.1 MB.

That 38.6 MB is the one-off seed for the content-addressed blob store in decision
30. **Per-patch image churn is not measured** — only one asset manifest has ever
been captured. Measure it at the second capture.

### Naming, re-measured 2026-08-26 on 1.20a

| Route | Assets named |
| --- | ---: |
| Item | 2,412 |
| Family | 1,163 |
| Resource | 1,083 |
| Scene | 320 |
| **Monster — new, decision 126** | **77** |
| **Named** | **5,055 of 18,311 — 27.6%** |
| Unnamed | 13,256 |

`AssetRepo` had four routes and none of them was the other half of the game's two
id namespaces, so `Boss2A.png` sat unnamed while `MonsterRepo` held its name --
Efaunt. Measured exhaustively: **78 of the 13,234 unnamed image stems are an
exact key in any repository at all**, and 77 of those are monsters. There is no
larger seam of this kind left.

**72 of the 353 gathered families need no binding at all**: every one of their
files is already named, almost always because the filename *is* an item's
internal name. Ten of them were sitting in the review round until decision 122
took them out. 270 are genuinely open.

### Naming on 1.19, measured 2026-08-25 after the scene table landed

| Route | Assets named |
| --- | ---: |
| Item — the filename *is* an item's internal name | 2,393 |
| Family — a hand-confirmed binding in `asset_families.toml` | 1,113 |
| Resource — Stencyl's `resources.mbs` | 1,074 |
| **Scene — Stencyl's `scenes.mbs`, new** | **318** |
| **Named** | **4,898 of 17,936 — 27.3%** |
| Unnamed | 13,038 |

Up from 4,580 and 25.5%. The 318 are `scene-<id>.mbs` and `scene-<id>.scn`, two
files per map across 159 maps — the whole `scene-` family, which is why the
estimate of "~318" turned out exact.

**`scenes.mbs` only reads where the installed `default.pak` matches the bundle**,
the same constraint `_resources.json` has. So 1.19 has scene names and the other
four captures never can: their paks are gone.

The largest unnamed families now are `FarmCrop` (330), `UISkillIcon` (295),
`sprite-2-` (233), `CookingPlate` (215) and `Plat` (203). 1,699 unnamed files have
no trailing number at all, so they have no family to bind.

