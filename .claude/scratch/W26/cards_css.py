"""W26's changes to Template:GameTable/styles.css, as replacements that each
must occur exactly once in the text they are applied to.

    apply(text) -> the changed text

Run alone, it applies them to the local copy and writes cards.css beside it.
"""

from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]

# The Main Page's frame (MediaWiki:Timeless.css, .mainpage-container), through
# the skin's variables so a card follows the light and dark themes. The shadow
# is the skin's --box-shadow written out: TemplateStyles refuses var() in
# box-shadow, and the skin's value is the same in both themes.
FRAME = """	border: 1px solid var(--accent-1);
	border-radius: 3px;
	background-color: var(--base-2);
	box-shadow: 0 0 8px rgba(0, 0, 0, 0.15);"""

CHANGES = [
    # A card's big fields (a cost, a material) at its foot: label beside
    # value, under a rule, at the bottom of the card so they line up across
    # a row (W26 decision 6).
    (
        """.gt-chip img {
	display: block;
	height: 1.4em;
	width: auto;
}""",
        """.gt-chip img {
	display: block;
	height: 1.4em;
	width: auto;
}

.gt-costs {
	display: flex;
	flex-direction: column;
	gap: 4px;
	margin-top: auto;
	padding-top: 6px;
	border-top: 1px solid rgba(128, 128, 128, 0.35);
	font-size: 0.9em;
}

.gt-body {
	padding-bottom: 6px;
}

.gt-cost {
	display: grid;
	grid-template-columns: minmax(5.5em, max-content) minmax(0, 1fr);
	gap: 2px 10px;
	align-items: baseline;
}

.gt-cost .gt-label {
	font-size: 0.85em;
	opacity: 0.75;
}

.gt-cost .gt-value {
	font-weight: 600;
	line-height: 1.5;
}

.gt-cost .gt-value img {
	vertical-align: middle;
	max-height: 1.6em;
	width: auto;
}""",
    ),
    # A chip's value keeps its line breaks (a list of costs): a block of
    # inline pieces, each piece a picture-and-number pair.
    (
        """.gt-chip .gt-value,
.gt-chip .gt-value span,
.gt-chip .gt-value a {
	display: inline-flex;
	align-items: center;
	gap: 4px;
	font-weight: bold;
}""",
        """.gt-chip .gt-value {
	display: inline-block;
	font-weight: bold;
}

.gt-chip .gt-value span,
.gt-chip .gt-value a {
	display: inline-flex;
	align-items: center;
	gap: 4px;
	vertical-align: middle;
}""",
    ),
    # Board cards and key lines take the frame; a card's own style (its colour)
    # is written on the card and still wins.
    (
        """.gt-card {
	min-width: 0;
	padding: 6px 8px;
	border: 1px solid rgba(128, 128, 128, 0.35);
	border-radius: 6px;
""",
        """.gt-card {
	min-width: 0;
	padding: 6px 8px;
""" + FRAME + """
""",
    ),
    (
        """	margin: 3px 0;
	padding: 6px 8px;
	border: 1px solid rgba(128, 128, 128, 0.35);
	border-radius: 6px;
	overflow-wrap: break-word;
	break-inside: avoid;
}""",
        """	margin: 3px 0;
	padding: 6px 8px;
""" + FRAME + """
	overflow-wrap: break-word;
	break-inside: avoid;
}""",
    ),
    # Upgrade cards: a grid of cards at every width (W26 decisions 1 and 2),
    # replacing the two-column list a wider screen had.
    (
        """/* Form upgrade, wider screen: a two-column list, name left, text and
   fields right. */
.gt-up {
	margin: 0.5em 0;
}

/* The cards themselves, under the caption: the part that folds. */
.gt-list {
	border: 1px solid rgba(128, 128, 128, 0.45);
	border-radius: 6px;
}

.gt-item {
	display: grid;
	grid-template-columns: minmax(9em, 14em) 1fr;
	grid-template-areas: "head body" "head chips";
	align-items: start;
	gap: 2px 12px;
	padding: 6px 10px;
	border-bottom: 1px solid rgba(128, 128, 128, 0.25);
}

.gt-item:last-child {
	border-bottom: 0;
}

/* A card with no text: its fields beside the name, centred, in a grid of
   columns that line up from row to row. */
@media screen and (min-width: 851px) {
	.gt-item.gt-bare {
		grid-template-areas: "head chips";
		align-items: center;
	}

	.gt-bare .gt-chips {
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(9.5em, 1fr));
		gap: 2px 14px;
	}
}

/* A list with no name column: the first column as wide as its picture. */
.gt-up-untitled .gt-item {
	grid-template-columns: max-content 1fr;
}
""",
        """/* Form upgrade: a grid of cards at every width, about four on a wide
   desktop and one on a phone; cards one height per row, content at the top.
   A card reads name, fields, text, then any further text line. */
.gt-up {
	margin: 0.5em 0;
}

/* The cards themselves, under the caption: the part that folds. Below the
   [Collapse] toggle, which would otherwise narrow the grid beside it. */
.gt-list {
	clear: both;
	display: grid;
	grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
	align-items: stretch;
	gap: 8px;
}

.gt-item {
	display: flex;
	flex-direction: column;
	min-width: 0;
	padding: 8px 10px;
""" + FRAME + """
}

.gt-item:hover {
	background-image: linear-gradient(var(--accent-3), var(--accent-3));
}
""",
    ),
    (
        """.gt-head {
	grid-area: head;
	display: flex;
	align-items: center;
	gap: 8px;
	font-weight: bold;
}
""",
        """.gt-head {
	display: flex;
	align-items: center;
	gap: 8px;
	margin-bottom: 6px;
	font-weight: bold;
}
""",
    ),
    # The picture on the Main Page's square, also for an item picture drawn
    # inside the name ({{ItemDisplay}}).
    (
        """.gt-pic {
	flex: none;
	display: flex;
	align-items: center;
	justify-content: center;
}
""",
        """.gt-pic,
.gt-name > span[typeof="mw:File"]:first-child {
	flex: none;
	display: flex;
	align-items: center;
	justify-content: center;
	border-radius: 3px;
	background-color: var(--accent-2);
}

.gt-name > span[typeof="mw:File"]:first-child {
	display: inline-flex;
	width: 48px;
	height: 48px;
	margin-right: 6px;
	vertical-align: middle;
}
""",
    ),
    (
        """.gt-body {
	grid-area: body;
	line-height: 1.45;
}
""",
        """.gt-body {
	line-height: 1.45;
}
""",
    ),
    (
        """.gt-chips {
	grid-area: chips;
	display: flex;
	flex-wrap: wrap;
	gap: 2px 14px;
	font-size: 0.85em;
}

.gt-chip {
	display: inline-flex;
	align-items: center;
	gap: 6px;
	min-width: 0;
	line-height: 1.4;
}

.gt-chip .gt-label {
	opacity: 0.75;
}
""",
        """.gt-chips {
	display: flex;
	flex-wrap: wrap;
	gap: 6px;
	margin: 0 0 6px;
	font-size: 0.85em;
}

.gt-chip {
	display: inline-flex;
	align-items: center;
	gap: 6px;
	min-width: 0;
	padding: 2px 10px;
	border: 1px solid rgba(128, 128, 128, 0.45);
	border-radius: 12px;
	background: rgba(128, 128, 128, 0.12);
	line-height: 1.4;
}

/* A long value (a list of costs) wraps inside its chip, never past the card. */
.gt-chip {
	flex-wrap: wrap;
	max-width: 100%;
}

/* A label holding a picture ([[File:Smithing.png]]LV) stays on one line. */
.gt-chip .gt-label {
	display: inline-flex;
	align-items: center;
	gap: 2px;
	white-space: nowrap;
	opacity: 0.75;
}
""",
    ),
    (
        """@media screen and (max-width: 850px) {
	/* Form upgrade, narrow: a card per row, the fields as chips above the
	   text; cards one height per row, content at the top. */
	.gt-list {
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
		align-items: stretch;
		gap: 8px;
		border: 0;
	}

	.gt-item {
		display: flex;
		flex-direction: column;
		min-width: 0;
		padding: 8px 10px;
		border: 1px solid rgba(128, 128, 128, 0.45);
		border-radius: 6px;
		background: rgba(128, 128, 128, 0.06);
	}

	.gt-item:last-child {
		border-bottom: 1px solid rgba(128, 128, 128, 0.45);
	}

	.gt-head {
		margin-bottom: 6px;
	}

	.gt-chips {
		gap: 6px;
		margin: 0 0 6px;
	}

	.gt-chip {
		padding: 2px 10px;
		border: 1px solid rgba(128, 128, 128, 0.45);
		border-radius: 999px;
		background: rgba(128, 128, 128, 0.12);
	}

	/* Form numbers""",
        """@media screen and (max-width: 850px) {
	/* A table's caption wraps and stays in view while the table scrolls, so
	   its [Collapse] is on the screen. */
	.gt-scroll table.gt-table > caption {
		position: sticky;
		left: 0;
		max-width: calc(100vw - 32px);
		white-space: normal;
	}

	/* Form numbers""",
    ),
    (
        """		grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
		align-items: stretch;
		gap: 8px;
	}

	.gt-ncards tr.gt-headrow {""",
        """		grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
		align-items: stretch;
		gap: 8px;
	}

	.gt-ncards tr.gt-headrow {""",
    ),
    (
        """	.gt-ncards tr.gt-group {
		grid-column: 1 / -1;
		padding: 0;
		border: 0;
		background: transparent;
	}""",
        """	.gt-ncards tr.gt-group {
		grid-column: 1 / -1;
		padding: 0;
		border: 0;
		background: transparent;
		box-shadow: none;
	}""",
    ),
    (
        """	.gt-ncards tr {
		padding: 8px 10px;
		border: 1px solid rgba(128, 128, 128, 0.45);
		border-radius: 6px;
		background: rgba(128, 128, 128, 0.06);
	}""",
        """	.gt-ncards tr {
		padding: 8px 10px;
	""" + FRAME.replace("\n\t", "\n\t\t") + """
	}""",
    ),
]


def apply(text: str) -> str:
    for old, new in CHANGES:
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"expected one occurrence, found {count}:\n{old[:200]}")
        text = text.replace(old, new, 1)
    return text


if __name__ == "__main__":
    source = (ROOT / "wiki" / "Template_GameTable_styles.css").read_text(encoding="utf-8")
    (HERE / "cards.css").write_text(apply(source), encoding="utf-8", newline="\n")
    print("cards.css written")
