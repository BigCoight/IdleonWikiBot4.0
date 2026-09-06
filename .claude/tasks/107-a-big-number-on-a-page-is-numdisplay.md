# Task 107 — A big number on a page is Numdisplay

The maintainer, 2026-09-07: *"we should get the changelog to use the NumDisplay
template on the wiki"*.

**Everything below was measured 2026-09-07 against the live wiki through
`api.php` and the 1.21 export. Re-take it.**

## What a page carries today

The game's numbers reach 36 digits — the largest monster HP in 1.21 is
**3 × 10³⁵** — and Task 79 settled that a page writes a number **positionally**,
because a reader comparing this patch against the last should see a number that
changed rather than a notation that did. So a changed HP prints in full:

```
{{patchnote|Monster hp total|1999999999999999891150461974085632|299999999999999990590098323753926656|2}}
```

Two 34-digit runs on one line, in a table cell, and a reader cannot tell at a
glance which is larger.

**1.21 does not show this** — it is a quiet patch and nothing on its pages runs
past four digits. The example above is from 1.20d. Re-measure on a busy pair.

## What the template does, measured

`{{Numdisplay}}` is `#invoke:NumberFormater` with `formattype=tooltip`. Expanded
through `action=expandtemplates`:

| given | shows | tooltip |
| --- | --- | --- |
| `300000000000000000000000000000000000` | **`3 E35`** | the full figure, comma-grouped |
| `1999999999999999891150461974085632` | `2 E33` | the full figure |
| `9999` | `9,999` | — |
| `5` | `5` | — |
| `0.001` | **`0`** | — |
| `0.000000002` | **`0`** | — |
| `2e-09` | **Lua error** | — |

**The big end is exactly what we want**: short to read, and the exact figure is
one hover away, so nothing is lost.

## The trap, and it is not hypothetical

**Below 1 the template renders `0`, and scientific notation makes it error.**

Task 79 made drop chances positional precisely so they would not read as
notation — a card that falls once in five hundred million is `0.000000002` on
the page. Through `Numdisplay` that becomes **`0`**, which reads as *never
drops*. That is the same failure 79 fixed at the other end, where a coin's
chance of `0` printed as `(0)` and read as never.

**This project already knows it.** `wiki/Template_SpelunkingPOW.wiki` says so in
its own words:

> *"`{{Numdisplay}}` renders 0.68 as `0`, so anything under 1 must not go
> through it."*

So the rule is not "wrap every number". It is a threshold, and getting it wrong
turns a rare drop into an impossible one on a public page.

## What to build

- **Wrap a number in `{{Numdisplay}}` on the wikitext changelog only**, where it
  is large enough to be worth it and safe to pass.
- **Never below 1**, and never in scientific notation. The threshold is the
  judgement here: `9,999` is a real improvement over `9999`, `5` is unchanged
  either way, and `0.68` is destroyed. Propose where the cut falls and why.
- **The wikitext renderer only.** The changelog has four — terminal, markdown,
  the app and wikitext — and `Numdisplay` exists on the wiki alone. This is the
  same shape as 79's `value_limit=None`, which is wikitext's and nothing else's.
- **Inside a `{{patchnote}}` cell.** Check a nested template renders there; the
  spelunking work found `{{DropTable/coin}}` could not.

## Acceptance

- **A rendered page, before and after**, on a pair whose numbers are actually
  large — 1.21 will not show it.
- **No value below 1 goes through the template**, proven over every number on
  every page, not sampled.
- **No page carries scientific notation into it.**
- **The other three renderers are byte-identical**, shown.
- **The exact figure is still reachable** — the tooltip carries it, so nothing a
  reader could previously read is gone.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/wiki/changes.py` is the wikitext renderer; `core/wiki/values.py:number` is
where 79 put the positional rule and gives the reason in its docstring.
`wiki/Template_SpelunkingPOW.wiki` and `wiki/Template_SpelunkingShopStore.wiki`
are this project's existing notes on the template's behaviour. Read the template
itself with `action=expandtemplates` — never a browser.
