# The phone rule for `MediaWiki:Mobile.css`

W19's rule for every `.wikitable` on a phone, for the maintainer to add to
`MediaWiki:Mobile.css` (the bot does not edit `MediaWiki:` pages). Decision 1
and 10 in [`decisions/look_w19.md`](../decisions/look_w19.md): live for
every reader, no opt-in.

## The rule

Appended to the end of `MediaWiki:Mobile.css`:

```css
/* Tables on a phone: each table scrolls sideways in its own box instead of
   widening the page; headers, captions and cells wrap only between words, and
   a caption stays in view while its table scrolls. */
@media screen and (max-width: 850px) {
	.mw-parser-output table.wikitable {
		display: block;
		overflow-x: auto;
		max-width: 100%;
	}

	.mw-parser-output table.wikitable > caption,
	.mw-parser-output table.wikitable th {
		white-space: normal;
	}

	.mw-parser-output table.wikitable > caption {
		position: sticky;
		left: 0;
		max-width: calc(100vw - 32px);
		text-align: left;
	}

	.mw-parser-output table.wikitable th,
	.mw-parser-output table.wikitable td {
		overflow-wrap: normal;
		word-break: normal;
	}
}
```

The `max-width: 850px` query is the wiki's own narrow-layout breakpoint
(`MediaWiki:Timeless.css` and `MediaWiki:Mobile.css` use it eight times);
wider screens that load the mobile skin are unchanged. Raised from 720 px on
2026-10-03 at the maintainer's request (sandbox revision 99643); the
measurements below were taken at 375 px, where both widths apply.

## What it fixes, measured 2026-10-03 at 375 px

| | Before | With the rule |
| --- | ---: | ---: |
| Articles laid out wider than the phone (shrunk to fit) | 105 | 6 |
| Tables running past the content column | 419 | 2 |
| Words broken inside a run of letters | 5 | 0 |

The rule was applied in the browser pane to the 115 articles that fail at
375 px. The 6 articles left are widened by tabber tab strips and by a table
without `.wikitable`. The caption lines were added after that run and tested
on Coral Reef, Divinity, Sneaking and the sandbox.

## Tested

- `User:BigCoight/sandbox/Phone Rule`, loading the rule through
  `User:BigCoight/sandbox/Phone Rule/styles.css` (TemplateStyles copy, which
  scopes under `.mw-parser-output` itself). Four bot tables. At 375 px: page
  375 px wide, each table a 361 px box scrolling its own content (Alchemy's
  charge table 750 px inside). At 1,280 px: tables unchanged (`display: table`).
- A caption centred across a scrolled table was cut off ("Charge Requirement
  f…"); the sticky caption lines keep it in view, wrapped, with its
  [Collapse] link.
