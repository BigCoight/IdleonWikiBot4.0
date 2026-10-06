# Handlers that read the game's tables

Rewritten from the game bundle, version **1.22**.

What the game does when something happens -- a screen drawn, a purchase
made, a scene set up -- wherever that code reads a shipped table. These
stand beside the rules in `../` and are not rules: they compute no answer,
and no check runs them. Each lists the table columns it reads as
`Section[column]`, `*` for a computed index.

| Behaviour | Handlers |
| --- | ---: |
| [ActorEvents_1](ActorEvents_1.md) | 3 |
| [ActorEvents_112](ActorEvents_112.md) | 1 |
| [ActorEvents_116](ActorEvents_116.md) | 18 |
| [ActorEvents_122](ActorEvents_122.md) | 3 |
| [ActorEvents_124](ActorEvents_124.md) | 2 |
| [ActorEvents_131](ActorEvents_131.md) | 2 |
| [ActorEvents_148](ActorEvents_148.md) | 1 |
| [ActorEvents_167](ActorEvents_167.md) | 13 |
| [ActorEvents_189](ActorEvents_189.md) | 3 |
| [ActorEvents_20](ActorEvents_20.md) | 8 |
| [ActorEvents_201](ActorEvents_201.md) | 24 |
| [ActorEvents_203](ActorEvents_203.md) | 2 |
| [ActorEvents_229](ActorEvents_229.md) | 7 |
| [ActorEvents_232](ActorEvents_232.md) | 19 |
| [ActorEvents_24](ActorEvents_24.md) | 1 |
| [ActorEvents_245](ActorEvents_245.md) | 2 |
| [ActorEvents_262](ActorEvents_262.md) | 1 |
| [ActorEvents_266](ActorEvents_266.md) | 12 |
| [ActorEvents_29](ActorEvents_29.md) | 28 |
| [ActorEvents_290](ActorEvents_290.md) | 2 |
| [ActorEvents_31](ActorEvents_31.md) | 1 |
| [ActorEvents_312](ActorEvents_312.md) | 19 |
| [ActorEvents_340](ActorEvents_340.md) | 21 |
| [ActorEvents_345](ActorEvents_345.md) | 2 |
| [ActorEvents_358](ActorEvents_358.md) | 5 |
| [ActorEvents_38](ActorEvents_38.md) | 9 |
| [ActorEvents_40](ActorEvents_40.md) | 1 |
| [ActorEvents_44](ActorEvents_44.md) | 3 |
| [ActorEvents_481](ActorEvents_481.md) | 18 |
| [ActorEvents_498](ActorEvents_498.md) | 12 |
| [ActorEvents_510](ActorEvents_510.md) | 12 |
| [ActorEvents_53](ActorEvents_53.md) | 3 |
| [ActorEvents_548](ActorEvents_548.md) | 18 |
| [ActorEvents_575](ActorEvents_575.md) | 1 |
| [ActorEvents_577](ActorEvents_577.md) | 23 |
| [ActorEvents_623](ActorEvents_623.md) | 20 |
| [ActorEvents_67](ActorEvents_67.md) | 1 |
| [ActorEvents_670](ActorEvents_670.md) | 24 |
| [ActorEvents_672](ActorEvents_672.md) | 4 |
| [ActorEvents_7](ActorEvents_7.md) | 1 |
| [ActorEvents_713](ActorEvents_713.md) | 19 |
| [ActorEvents_741](ActorEvents_741.md) | 30 |
| [ActorEvents_81](ActorEvents_81.md) | 1 |
| [ActorEvents_91](ActorEvents_91.md) | 3 |
| [ActorEvents_93](ActorEvents_93.md) | 1 |
| [Design_23_23_EveryScene](Design_23_23_EveryScene.md) | 11 |
| [SceneEvents_10](SceneEvents_10.md) | 11 |
| [SceneEvents_110](SceneEvents_110.md) | 1 |
| [SceneEvents_112](SceneEvents_112.md) | 1 |
| [SceneEvents_113](SceneEvents_113.md) | 1 |
| [SceneEvents_115](SceneEvents_115.md) | 1 |
| [SceneEvents_135](SceneEvents_135.md) | 1 |
| [SceneEvents_136](SceneEvents_136.md) | 1 |
| [SceneEvents_139](SceneEvents_139.md) | 2 |
| [SceneEvents_19](SceneEvents_19.md) | 2 |
| [SceneEvents_20](SceneEvents_20.md) | 2 |
| [SceneEvents_21](SceneEvents_21.md) | 3 |
| [SceneEvents_22](SceneEvents_22.md) | 1 |
| [SceneEvents_3](SceneEvents_3.md) | 1 |
| [SceneEvents_31](SceneEvents_31.md) | 1 |
| [SceneEvents_39](SceneEvents_39.md) | 1 |
| [SceneEvents_43](SceneEvents_43.md) | 1 |
| [SceneEvents_45](SceneEvents_45.md) | 1 |
| [SceneEvents_46](SceneEvents_46.md) | 7 |
| [SceneEvents_48](SceneEvents_48.md) | 1 |
| [SceneEvents_49](SceneEvents_49.md) | 1 |
| [SceneEvents_74](SceneEvents_74.md) | 1 |
| [SceneEvents_75](SceneEvents_75.md) | 1 |
| [SceneEvents_94](SceneEvents_94.md) | 4 |

**462 handlers across 69 behaviours.**
