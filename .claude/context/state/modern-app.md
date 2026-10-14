# The modern app: measurements

Measured 2026-10-14 on `task-37-modern-app` (main merged at 31c1ae30), on 1.22,
in the worktree app with 1.22's sections, exports and fact histories copied in
from the main checkout.

## Page width at 1280 px

`document.documentElement.scrollWidth` with the viewport at 1280 x 800; 1265
is 1280 less the vertical scrollbar.

| Page | Width |
|---|---:|
| `/` (update day), `/report` | 1265 |
| `/not-yet-read/tables`, `/not-yet-read/code` | 1265 |
| `/data?repo=CardRepo` | 1265 |
| `/find?q=Copper` | 1265 |
| `/catalogue`, `/catalogue/CardRepo` | 1265 |
| `/label`, `/label?section=Hints`, `/label?repo=GemShopEvolvingBundleRepo` | 1265 |
| `/rules`, `/handlers` | 1280 |
| `/facts` | 1265 |
| `/facts/code?fact=anvil_point_costs` | 1265 (1484 before: an unbroken mark label) |
| `/capture?find=Grasslands2` | 1265 |
| `/commands`, `/commands/update`, `/jobs`, `/commit`, `/subjects/new` | 1265 |
| `/changelog` | 1280 (the re-deriving page) |
| `/review` | fails: `SectionNotFound _server_leaderboard_history` in the copied 1.22 sections |

## The labeller

- `Hints`: levels `list of 4`, `4 lists of 10-26`, `62 lists of 2`; offered
  **nested, 2 deep** first. Labelled `world`, `position`, `title`, `text`:
  preview 62 rows keyed `0:0`..`3:9`. A save in the worktree wrote the model,
  repository, test and change note; its check job passed every step (ruff,
  mypy, the test, `export --only HintRepo` keyed `0:15` etc., wiki data). The
  four files were then removed: the maintainer labels `Hints`.
- 80 sections of 1.22 nothing reads are listed; each with its levels and
  likeliest preset.
- Reopening: 18 repositories' `build()` is exactly what the writer generates
  (all flat, keyed by a column); the older structural check still recognises
  the rest of the flat generated ones.

## Capture

- `?find=Grasslands2`: 6 functions, now named
  `scripts.ActorEvents_12._customBlock_RunCodeOfType`,
  `scripts.CustomLists.ItemToCraftCostTYPE`,
  `scripts.CustomLists.PostOfficePossibleOrders`,
  `scripts.CustomMapsREAL.MonsterDrops`, `scripts.DialogueDefinitions.make`,
  `scripts.ItemDefinitions3.make`.
- One click on `"Grasslands2"`: branch `RunCodeOfType.Costs2TypeAnvilPA`; first
  offer "Threshold chain: 26 steps, AnvilPAstats[2] to text", no anchor;
  "Already captured by `anvil_point_costs`".
- Offer time: 24.7 s and 24.1 s per click before the shaped facts' records
  were held per build (every offer read every shaped fact).
- Tracing every fact for the tint: 21.6 s once per build; 716 spans from 61
  facts. `anvil_point_costs` marks the whole chain (bytes 4035981-4037778).
- The class-name lookup as one regular expression over the bundle took over
  two minutes; read outward from each literal `.__name__="` it is instant.
- Bundle parse with steps named: about 21.5 s (read, parse, functions,
  handlers).

## Tests

`tests/test_app_crawl.py` stalls in `/facts` when `generated/facts/` holds the
real histories (over ten minutes, on `main` too); it passes in 68 s with the
folder moved aside. See `.claude/tasks/crawl-test-reads-the-real-fact-histories.md`.
