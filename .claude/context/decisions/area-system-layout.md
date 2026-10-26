# Area/system layout: the rulings for the move

The register's E1-E3 ([`review/register.md`](../review/register.md) section 5) and
[`manageable-code.md`](manageable-code.md) set the target tree; these settle what they left
open. The maintainer, 2026-10-27, accepting each recommendation.

| Question | Answer | Reason |
| --- | --- | --- |
| Folder names | `places.folder` in snake case: `repos/world_5/the_caverns/the_bell/`; a system named as its area is the area's folder (`repos/items/`). Files that hold no repository go to `repos/_core/`, models no place owns to `models/_core/`, subjects' shared helpers to `subjects/_core/`. | The register's own example; one function names the export folder and the package folder. |
| A model's place | The place of the repository whose `Repository[Model]` names it. A model several places use sits at their deepest shared folder (`gaming_place` -> `models/world_5/gaming/`, `sushi` -> `models/world_7/`); with no shared area, `models/_core/` (`owl_upgrade`, `level_curve`, `base`). A model no repository names sits by the same rule with the models and repositories importing it; one nothing imports goes to `models/_core/`. | Derived from what the code already declares; nothing typed. Measured: 446 of 511 model modules have one owning place, 10 several, 55 none. |
| Repositories a fact publishes (43) | Each becomes a written class in its place (`fact = ...`, `key`, `place`); the fact loses `publish=`, and `new-fact` writes the class. Class names, keys and output unchanged. | A repository is a file in its place like every other; a run-time class has no file to move. |
| A subject's place | Declared on the class (`place = Place("Construction")`), checked by a test: the page reads at least one repository of the declared system, or the place is `Place(ALL_SYSTEMS)`. A helper one subject uses moves with it; one shared by several goes to `subjects/_core/`. | The computed place misfiles pages (Construction under All systems, Stamps under Items, Pack Mule and Quest under World 1/Anvil, Item under Plumbing/Text). |
| `_reads.json` | `move-places --reads <file>` rewrites a trace's module paths; run once on `main`'s `generated/` after the merge. Without it the next `--changed-only` builds every page once. | The file is generated output outside a worktree. |
| A recorded section index absent from an older build | An entry whose evidence is `rule` is claimed only on builds whose code names the rule. `Research[63]` (`VaultUpgMaxLV_most`): Research holds 52 entries on 1.22, 63 on 1.23, 64 on 1.24; the name occurs in 1.24's code only (5 times). | The bound is read from the game, not typed. |
