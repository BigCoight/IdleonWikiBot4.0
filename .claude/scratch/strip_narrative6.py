"""Sixth pass: the Slab grid cell."""

from __future__ import annotations

import pathlib

DOC = """<noinclude>
One cell of the Slab grid: the item's picture, and its name underneath in small
text. Called by a Cargo query with <code>format=template</code>, once per item.

'''A flex cell, not a table cell.''' Cargo joins <code>format=template</code>
results with nothing between them and cannot count to a row break, so a table
would need a module to lay out. These wrap themselves and reflow to whatever
width the reader has, as the game's own Slab does.

=== Usage ===
<pre>{{#cargo_query:tables=ItemData
|fields=Name,CONCAT(SlabOrder+1)=Position
|where=SlabOrder >= 0
|order by=SlabOrder
|format=template
|template=SlabGrid/Cell
|named args=yes
|limit=2000
}}</pre>

=== Position is the slab's own numbering, counted from 1 ===
Drawn small in the cell's top corner. <code>SlabOrder</code> counts from '''0'''
and a reader counts from 1, so the query adds one:
<code>CONCAT(SlabOrder+1)=Position</code>. The <code>CONCAT</code> is required:
Cargo refuses <code>SlabOrder+1</code> and <code>(SlabOrder+1)</code> as field
names, and accepts the expression wrapped in a function.

A cell called without <code>Position</code> draws no number.

=== Every cell is the same height, and no name is cut ===
The name sits in a block three lines tall, which is what the game's longest name
needs. The height is fixed and nothing is clipped &mdash; no
<code>-webkit-line-clamp</code>, no ellipsis, nothing hidden behind a tooltip.

=== The picture is the name ===
A cell draws <code>[[File:''Name''.png]]</code>, so an item whose picture has
not been uploaded under that name shows a broken image rather than nothing. This
includes an item the wiki renamed, whose file is still under the game's name:
''Goldfish (Dungeon)'' looks for a file that does not exist while
''Goldfish.png'' does.

<code>#ifexist</code> would hide them and '''must not be used here''': it is an
expensive parser function, the limit is 100 a page, and this page draws a cell
for every item in the Slab.
</noinclude>"""

path = pathlib.Path("wiki/Template_SlabGrid_Cell.wiki")
text = path.read_text(encoding="utf-8")
at = text.index("</noinclude>") + len("</noinclude>")
path.write_text(DOC + text[at:], encoding="utf-8")
print("rewrote", path.name)
