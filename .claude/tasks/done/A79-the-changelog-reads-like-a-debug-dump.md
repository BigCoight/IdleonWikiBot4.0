# Task A79 — The changelog reads like a debug dump

The maintainer, 2026-09-04, on the wikitext changelog:

> *"we should have an ignored fields somewhere when doing changelogs"*
> *"i want it to be ignored in the changelog but not the exports"*
> *"i need a rework and cleanup of the wiki changelog. it currently looks
> disgusting"*

The evidence is a page the maintainer pasted at `User:BigCoight/sandbox` — one
`ItemRepo` changelog, 109 lines. **Read it through the API, never a browser.**
`action=query&prop=revisions&rvslots=main` with the client's own user agent
returns it; a plain `action=raw` is refused with a 403.

**Everything below was measured 2026-09-04, before Task A80 landed. Re-take it,
and re-render the page: 80 changed what `Sources` rows say.**

## The mechanism already exists and is empty

`Meta.hide` — *"Fields a changelog leaves out. Ships empty"* — is declared in
`META_KEYS`, read at `diff/presentation.py:201`, honoured on both the new-row
and changed-row paths (`diff/changelog.py:646`, `:700`), and its count is
printed by **all four** renderers: text and markdown (`changelog_render.py:111`,
`:196`), wikitext (`wiki/changes.py:136`) and the app
(`templates/changelog_page.html:70`).

**No model declares it.** Nothing is hidden today.

**It cannot reach the export**, which is the maintainer's constraint and is
already structural rather than a promise: `core/export/` imports nothing from
`core.diff`, and `Meta.hide` is read only in `diff/presentation.py`. Say so with
a test rather than leaving it true by accident.

This is also the field-level answer to a question `changelog_pages.toml` refuses
to take: that file drops a **whole page** and its header is explicit that *"it is
noisy" is not a reason*. A noisy **field** had nowhere to go until now.

## What the page actually shows

```
{{patchnote|Sources [0]|--|{"kind": "Code", "reference": "scripts.ActorEvents_1._event_KILL", "n…|1}}
{{patchnote|Kind|--|Code|2}}
{{patchnote|Reference|--|scripts.ActorEvents_1._event_KILL|2}}
{{patchnote|Quantity|--|1|2}}
{{patchnote|Origin|--|CodeGrantRepo|2}}
{{patchnote|Runtime|--|false|2}}
```

Three separate faults, and they are not the same fix.

**1. The parent row repeats its own children.** `Sources [0]` prints the whole
object as JSON and then every field of it prints again underneath. `FieldLine.inside`
was built for exactly this and says so: the fields *"travel with the line and a
renderer draws what it has room for."* The wikitext renderer draws **both**.
That is a renderer decision in `wiki/changes.py`, not a change to the differ.

**Task A76 made this worse, correctly.** It removed the elision from pages by
passing `value_limit=None` (`cli/wiki.py:214`), which was right — an ellipsis on
a page is a value that looks like a value and is not one. But with no limit the
redundant parent row is now the *entire* JSON object on one line. **Removing the
parent's value is the fix the elision fix was standing in for.**

**2. `Origin` and `Runtime` are on every source row.** `Source.origin` exists so
*"a wrong source is traced back to the route that produced it"* — a debugging
field, on a public patch note, saying `CodeGrantRepo` to a reader who has never
heard of one. These are the first two candidates for `Meta.hide`.

**3. `Reference` is an engine symbol — and Task A80 has since fixed this.**
`scripts.ActorEvents_670._customEvent_OwlStuffz` no longer reaches the export: no
source quotes the engine, `Drop: w7b9` is now `Drop: Ancientfish`, and sources
carrying no name at all fell from 5,749 to 696. **Re-render the page before
believing the sample above** — it was captured before 80 landed, and part of what
made it unreadable is already gone.

What has not changed is the rule: **`reference` is still not yours to hide.** It
is an identifier, the model now says so outright, and the 696 that stay nameless
are admitted gaps. Hiding an admitted gap is decision 22 undone quietly.

## What is already good, and stays

> *"**1528 rows changed only in `Slab order`.** It rose by 2 on 1176 and by 1 on 352."*

That line is the best thing on the page: a collapse that reports what it collapsed.
Whatever you do, more of that and none of it lost.

## The rule you are asked for

A field belongs in `Meta.hide` when **it changes without the game changing**, or
when **it is addressed to us rather than to a reader**. Provenance, ordering
bookkeeping and build metadata qualify. "It changed a lot" does not — 1,528 rows
of `Slab order` is a collapse, not a hiding.

**Bring the list as a proposal with the reason on each entry**, the way
`changelog_pages.toml` requires. The maintainer decides.

## Acceptance

- **A rendered `ItemRepo` page, before and after, both pasted.** The page is the
  deliverable and a count is not evidence.
- **No row prints a value that its own children repeat.**
- **No page carries an ellipsis** — 76's guarantee still holds.
- **`Meta.hide` is populated**, each entry with its reason, and the count still
  reaches all four renderers.
- **A test that the export is byte-identical** with fields hidden — the
  maintainer asked for this explicitly.
- **The collapse lines survive**, and you show one.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`diff/presentation.py:1-31` documents all three `Meta` keys; `_one_sided` and
`_fields_of` at `diff/changelog.py:469-521` build the duplicated pair;
`wiki/changes.py:136` draws it; `overrides/layout/changelog_pages.toml`'s header
is the house style for a file of declared exceptions with reasons.
