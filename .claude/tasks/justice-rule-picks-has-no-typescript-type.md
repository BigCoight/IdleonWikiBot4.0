# Give `JusticeRule.picks` a type TypeScript can express, so `export` and `update` finish

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`idleonwikibot/models/world5/hole/justice_rule.py`, `tests/`

## What was measured (2026-10-14, main at `10a93ee9`)

`idleonwikibot/models/world5/hole/justice_rule.py:23` declares
`picks: list[dict[str, Any]]`. The TypeScript export refuses `Any`:

```
>>> model_source(JusticeRule, None)
UnsupportedType: Cannot express JusticeRule.picks (typing.Any) in TypeScript.
Add a rule to export/ts_export.py.
```

An `update` of the installed build (1.22, `49a106e5ea60`) run into a scratch
archive with the Task 31 branch ended `failed` after 605 s, in its export
stage, with that exception raised from `export_all` -> `export_typescript`
(`core/export/run.py:146`). The model arrived in `72f312d2` (2026-10-13). Every
`export` without `--no-typescript`, and every `update`, fails the same way on
main.

## What to do

Type `picks` with the shape its rows have (a model, or a `TypedDict` the
exporter can express), not `Any`. Rule: a model field is typed by what the game
puts in it; widening to `Any` is what the exporter refuses. Then a test that
`model_source(JusticeRule, None)` succeeds, and an export of 1.22 that finishes.
