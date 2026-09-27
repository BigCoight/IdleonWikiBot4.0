# Task A107 — A number on a page uses the wiki's own templates

The maintainer, 2026-09-07: *"we should get the changelog to use the NumDisplay
template on the wiki"*, and then: *"We also have ChanceDisplay, we can get the
changelog output to use"*.

**They are two ends of one job.** `Numdisplay` is right for the large end and
destroys the small; `Chancedisplay` is built for the small end and takes the
notation `Numdisplay` throws on. Neither is right everywhere, and choosing
between them is the whole task.

**Everything below was measured 2026-09-07 against the live wiki through
`api.php` and the 1.21 export. Re-take it.**

## What a page carries today

The game's numbers reach 36 digits — the largest monster HP in 1.21 is
**3 × 10³⁵** — and Task A79 settled that a page writes a number **positionally**,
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

## `Chancedisplay`, measured the same way

`{{Chancedisplay}}` is `#invoke:Chancedisplay`, and its own documentation says it
is *"for outputting correctly formatted percentages"*. Expanded:

| given | shows |
| --- | --- |
| `0.000000002` | **`1 in 500 M`** and `2 E-7%` |
| `2e-09` | the same — **it takes the notation `Numdisplay` errors on** |
| `0.001` | `1 in 1 K` and `0.1%` |
| `0.28` | `1 in 3.57` and `28%` |
| `1` | `1 in 1` and `100%` |

It also takes `raretip=1`, which prefixes `~`.

**So the value `Numdisplay` renders as `0` is the value `Chancedisplay` renders
as `1 in 500 M`.** The two templates cover each other exactly, and the failure
below is what happens if only one is used.

## The trap, and it is not hypothetical

**Below 1 the template renders `0`, and scientific notation makes it error.**

Task A79 made drop chances positional precisely so they would not read as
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

## Task A108 moved the ground under both measurements

**Re-measure before building.** 108 rewrote `Module:NumberFormater` from the
game's own display code and made `Chancedisplay` borrow it, so both templates
behave differently from the versions measured above once those pages are
published. It also fixed a fault worth knowing about here: `tostring` writes a
small float as `2e-06`, whose digits read as `206`, so **a millionth displayed
as two hundred and six**.

**And it settled a third category this task needs.** 108 writes arcade prices
with separators rather than through `{{Numdisplay}}`, because the template turns
284,977 into `285 K` — *"right for a bonus you read past, wrong for a price you
save up for."* So a field is not simply a probability or a quantity: some
quantities must not be abbreviated at all. The field list has three answers, not
two.

## What to build

- **Which template a number gets is a property of the field, not of the value.**
  That is the design point. `Chance` is a probability whatever its magnitude and
  belongs to `Chancedisplay`; `Monster hp total` is a quantity and belongs to
  `Numdisplay`; a bare `x1` nobody has named belongs to neither. **A rule that
  reads only the number would send a `0.5` meaning half a level to
  `Chancedisplay` and publish it as `1 in 2`.** The changelog already knows each
  line's field name — that is what it prints in the first column.
- **Wrap on the wikitext changelog only**, and say which fields go to which
  template, with the reason. Propose the list; the maintainer decides it.
- **The wikitext renderer only.** The changelog has four — terminal, markdown,
  the app and wikitext — and `Numdisplay` exists on the wiki alone. This is the
  same shape as 79's `value_limit=None`, which is wikitext's and nothing else's.
- **Inside a `{{patchnote}}` cell.** Check a nested template renders there; the
  spelunking work found `{{DropTable/coin}}` could not.

## Acceptance

- **A rendered page, before and after**, on a pair whose numbers are actually
  large — 1.21 will not show it.
- **No value below 1 reaches `Numdisplay`**, proven over every number on every
  page, not sampled.
- **No value reaches `Chancedisplay` that is not a probability**, by the same
  check. A quantity rendered as `1 in 2` is the same class of wrong.
- **The field list**, with what each field is and which template it takes.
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
