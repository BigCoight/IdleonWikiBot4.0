# Facts pass timing, 1.22 (`49a106e5ea60`)

Measured 2026-10-04 on task 17's branch. Whole `extract --version 1.22
--facts-only`, bundle parse included.

| Code | Elapsed | `dialogue` |
|---|---:|---:|
| before (run beside a 1.00 extraction) | 841 s | ~423 s |
| after | 287 s | 15 s |

1.00 after: 249 s (before: 764 s). `_customblocks.json` byte-identical on both.

All 126 facts read in 279 s; 93 have `block=None` and take 278 s of that.

| Fact | s | What it scans |
|---|---:|---|
| `dialogue` | 15.1 | whole tree: calls to the dialogue function, every `this._x.push` |
| `companion_legacy_odds` | 12.7 | whole tree by Python walk (0 queries) |
| `frog_cauldron` | 11.8 | whole tree, 31 queries |
| `forge_card_drop` | 11.8 | whole tree, 9 queries (11.7 s in them) |
| `obol_rules` | 10.3 | whole tree, 5 queries |
| `killroy_shop` | 10.1 | whole tree, 141 queries (9.8 s) |
| `event_screen` | 9.5 | whole tree, 1152 queries (4.2 s) |
| `mega_rewards` | 9.4 | whole tree |
| `scene_portals` | 8.6 | whole tree |
| `spelunking_auto_mode` | 8.2 | whole tree |
| `killroy_room` | 7.0 | whole tree |
| `event_box_drop` | 7.0 | whole tree |
| `event_boxes` | 6.5 | whole tree |
| `egg_rules` | 6.3 | whole tree |
| `crossover_rewards` | 6.0 | whole tree |

One tree-sitter query over the whole bundle costs 2.2 s; one Python `walk`
8.1 s (10.7 M nodes). "What it scans" for rows other than the first six is the
`block=None` flag; their query counts were not profiled.
