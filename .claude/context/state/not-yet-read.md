# Not yet read: measurements

Measured 2026-10-06 on 1.22 (bundle `49a106e5ea60`), compared against 1.21
(`47a60ba994e6`).

| | 1.22 |
| --- | ---: |
| Sections extracted | 311 |
| Sections no repository reads | 115 |
| Handlers | 462 (4 new, 78 changed from 1.21's 458) |
| Handler column reads, as written | 1,486 spellings; 1,006 (section, column) pairs over 213 sections |
| Columns read by the game, in sections a repository reads, that no repository reads | 15 |
| Exported columns marked `asked` | 25 |
| Literal structures found in rules and handlers | 333, before branches a Rules fact holds, facts, positions and duplicates are set aside |
| Read by a fact (sliced and kept) | 93 |
| Screen-position lists set aside | 23 |
| Code entries listed | 179, 37 new against 1.21 |
| Noise in the code list's top 20 | 5 |
| Traced facts pass | 279 s |
| Recording every repository's reads | 69 s, 424 repositories, 0 failing |
| Whole `not-yet-read` gather | 372 s |

The brief's "650 pairs" is not reproduced: the handler export lists 1,006
distinct (section, last index) pairs, 779 with a literal last index.
