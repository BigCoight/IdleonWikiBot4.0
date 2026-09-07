# How the game writes a number

**Measured 2026-09-07 on the installed 1.21 bundle.** Not in `logic/`: that
directory holds the game's *rules*, deciphered, and this is display code. It was
read out of the bundle directly, and this file is the record of it.

The wiki's `Module:NumberFormater` does the same job and had drifted from it.

## The ladder

Below a thousand the game floors and writes the digits. From there a suffix
covers **three** powers of ten, and across those three the divisor climbs while
the decimals shrink — two, one, none. So the result carries **three significant
figures** the whole way up.

| Range | What it writes | Example |
| --- | --- | --- |
| under 1,000 | the whole number | `999` |
| under 10⁴ | hundredths, `K` | `1.24 K` |
| under 10⁵ | tenths, `K` | `12.4 K` |
| under 10⁶ | whole, `K` | `124 K` |
| under 10⁷ | hundredths, `M` | `1.24 M` |
| under 10⁸ | tenths, `M` | `12.4 M` |
| under 10⁹ | whole, `M` | `124 M` |

and so on through **B**, **T**, **Q** and **QQ**, each taking three ranges the
same way. **QQ is the last suffix**; it ends at 10²¹.

**There is no QQQ.** At 10²¹ the game stops using suffixes and writes an
exponent instead: two decimals, an `E`, and the power — `4.29E38`. A second
form writes one decimal and a lowercase `e`.

**Every band rounds up.** Not to nearest: `ceil`. 1,001 is `1.01 K`, and 99,999
is `100 K`.

## The small end

A suffix would ruin a number under a hundred, so the game has **five** other
ways of writing one. Each is a sliding scale -- the smaller the number, the more
decimals it keeps -- and all of them round to **nearest**, unlike the ladder
above, which rounds up.

| Mode | Rule |
| --- | --- |
| *default* | under 1,000: the whole number, floored. `0.07` becomes `0` |
| *micro* | over 10: whole. Over 0.1: one decimal. Over 0.01: two. Otherwise three |
| *small* | under 1: two decimals. Otherwise one |
| *smallish* | under 10: one decimal. Otherwise whole |
| *smaller* | under 10: two decimals. Otherwise one |
| *bigish* | under 10,000: the whole number, no suffix |

**Four of the five only apply below 100.** *small*, *smallish* and *smaller* sit
inside that test, so above it they fall through to the ladder. *micro* is
checked before it and covers any size, which is why `micro` writes 1,234 as
`1234` and never abbreviates.

What each looks like:

| number | default | micro | small | smallish | smaller |
| --- | --- | --- | --- | --- | --- |
| 0.004 | 0 | **0.004** | 0 | 0 | 0 |
| 0.07 | 0 | 0.07 | 0.07 | 0.1 | 0.07 |
| 9.99 | 9 | 10 | 10 | 10 | **9.99** |
| 15.25 | 15 | 15 | 15.3 | 15 | 15.3 |
| 62.5 | 62 | 63 | 62.5 | 63 | 62.5 |
| 250.7 | 250 | 251 | 250 | 250 | 250 |

## Really small numbers: the game has no answer

Its finest mode is *micro*, which rounds to three decimals. So **0.001 is the
smallest number the game can write**, and anything under 0.0005 comes out of
every one of the six modes as `0`:

| 0.00004 | default `0` | micro `0` | small `0` | smallish `0` | smaller `0` |
| --- | --- | --- | --- | --- | --- |

That is fine in a game, where a number that small is a rate you see multiplied
up rather than printed. It is not fine on a page describing the rate itself.

**So the wiki keeps three significant figures for any fraction**, which is the
rule the suffix ladder already follows at the other end -- `1.24 M`, `124 M`.
One rule then covers the whole range rather than two that meet in the middle,
and nothing that is not zero is ever printed as zero.

| 0.0000123 | 0.00004 | 0.004 | 0.07 | 9.99 | 15.25 | 250.7 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.0000123 | 0.00004 | 0.004 | 0.07 | 9.99 | 15.3 | 251 |

This is the module's one departure from the bundle, and it is marked in the
code. Whole numbers are the game's behaviour exactly.

## Where the wiki module differed

Measured across 25 numbers spanning 1 to 4×10³⁸.

| | the game | `Module:NumberFormater` |
| --- | --- | --- |
| suffixes | K M B T Q QQ | K M B T Q QQ **QQQ** |
| past 10²¹ | `1E21`, `3E22` | `1 QQQ`, `30 QQQ` |
| precision | three significant figures | always one decimal |
| 1,234,567 | `1.24 M` | `1.2 M` |
| 123,456,789 | `124 M` | `123.5 M` |
| rounding | up | to nearest |
| starts abbreviating at | 1,000 | 100,000 |
| fractions | *smaller* mode keeps two decimals | dropped: `0.07` becomes `0` |

The last row is why a spelunking shop price needed a guard on the page: the
cheapest upgrade's base cost is 0.07 and the module printed it as free.
