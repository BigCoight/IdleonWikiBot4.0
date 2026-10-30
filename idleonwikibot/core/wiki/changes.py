"""A patch's changes, as the wiki's two-column changelog.

The same facts the app's changelog shows, in the form the wiki's pages use: two
columns side by side, what changed on the left and what arrived on the right.
The columns are literal ``div`` markup rather than a template, because that is
what the wiki's own pages carry.

**Rows that went away have nowhere to go in a two-column form**, and dropping
them silently would be a change nobody could disagree with. They keep the left
column under a heading that says what they are.

One page per repository, under the category the repository declares, which is
where the wiki already keeps them.

**A page is not a screen, and the difference is what this module exists for.**
Three things a reader tolerates in a terminal are wrong on a page somebody
else reads:

* **No value is ever cut.** An elision published to a wiki is a value that
  looks like a value and is not one, which is this project's first principle
  broken in public. The page asks :func:`diff.changelog.build` for whole
  values; the app and the terminal keep their limit.
* **No value is ever JSON.** A field holding a structure is written as the
  lines of the things inside it, which is what a reader came for; the JSON is
  the shape this project's export happens to have.
* **Nothing is written in markdown.** A page note is prose on a wiki page, and
  `**bold**` there is four visible asterisks.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from idleonwikibot.core.diff.changelog.common import ABSENT
from idleonwikibot.core.diff.changelog.pages import FieldLine, Page, PatchPages, RowLine
from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.subjects import Subject, SubjectKind
from idleonwikibot.core.wiki import numbers, template
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.combined_captures import source_names
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.registry import all_repositories

#: The markup that opens the pair of columns, and what closes them.
OPEN = '<div class="GenericFlex"><div class="GenericChild">\n'
BETWEEN = '</div><div class="GenericChild">\n'
CLOSE = "</div></div>"

#: How deep a line sits. The row's own name is at the top, its fields one in,
#: and a field inside one of the row's values one further.
ROW, FIELD, INSIDE = 0, 1, 2

#: Where a capital starts a new word in a repository's class name, as the
#: reference's own rule spells it: before a capital following a lower-case
#: letter, and before the last capital of a run that begins a word.
#: ``SlabItemOrderRepo`` is `Slab Item Order`, ``NPCRepo`` would be `NPC`.
_CAMEL = re.compile(r"([a-z](?=[A-Z])|[A-Z](?=[A-Z][a-z]))")

#: Repositories whose published page is not the name the rule derives. The one
#: the reference carries: `Specific Item` is what the rule gives and `Items` is
#: what the wiki has, so writing the derived name would create a second page
#: for a thing that already has one.
TITLE_OVERRIDES = {"SpecificItemRepo": "Items"}

#: The module drawing one build's changelog page from its data page.
MODULE = "Changelog"

#: Where a written changelog tree records which pair of builds it is of. Named
#: with a leading underscore like the export's other records, so it sorts above
#: the category directories and is visibly not a page.
PAIR = "_pair.json"

#: Markdown a page note is written in for the terminal and the app, and which
#: means nothing on a wiki page. Emphasis is dropped rather than translated:
#: the sentence says what it says, and `''bold''` in a table cell is noise.
_MARKDOWN = re.compile(r"\*\*|`")


def page_name(repository: str) -> str:
    """One repository's page, as the wiki addresses it.

    The published name is **not** the folder the file is filed under.
    ``changes/<Category>/<Repo>.txt`` is a filing convention this project keeps
    because the reference export has it and `wiki-diff` compares against it;
    the page is ``Changelog/<version>/<Name>``.

    **A page is called what it calls itself.** The name is the heading the page
    carries -- the model's own title, through :func:`style_for` -- because the
    two disagreeing is a page addressed `Upgrade` whose first line reads
    `Spelunking Upgrade`, and the bare word is one of eleven repositories it
    could have been. `Chapter`, `Discovery` and `Tunnel` are the same three
    words short, and `Uses` is `Item Uses`.

    **The class name is the fallback**, split on its capitals: an archived
    export names repositories this build no longer has, and a page under the
    derived name is better than a page under none.

    Args:
        repository: The repository's class name, `SlabItemOrderRepo`.

    Returns:
        The page's name within a version -- `Slab Item Order` -- without the
        ``Changelog/<version>/`` that addresses it on the wiki.
    """
    if repository in TITLE_OVERRIDES:
        return TITLE_OVERRIDES[repository]
    return style_for(repository).title or _CAMEL.sub(
        r"\1 ", repository.removesuffix("Repo")
    )


def page_title(version: str, repository: str) -> str:
    """The whole page name, as it is addressed on the wiki."""
    return f"Changelog/{version}/{page_name(repository)}"


#: A build from before the game's renumbering at 1.00 (``archive-old/``): ``O2.35``,
#: or a capture known only by its date.
_EARLY = re.compile(r"O(\d.*)")
_DATED = re.compile(r"\d{4}-\d\d-\d\d[a-z]?")


def wiki_label(version: str) -> str:
    """What the wiki calls a build: an early-access build is ``EA``-prefixed
    (``O2.35`` is ``EA2.35``, ``2021-04-02`` is ``EA 2021-04-02``); every other
    build is its own label."""
    if found := _EARLY.fullmatch(version):
        return f"EA{found.group(1)}"
    if _DATED.fullmatch(version):
        return f"EA {version}"
    return version


def hub_title(version: str) -> str:
    """The page one version's changelog pages hang under."""
    return f"Changelog/{wiki_label(version)}"


def hub_text(version: str) -> str:
    """That page, whole: one call of ``Module:Changelog``.

    The module draws everything from ``Module:Changelog/<version>/data.json``,
    so the page is written once and left alone. The pages of 1.22 and earlier
    are `Template:Patchnote/display` calls over per-repository subpages, and
    stay as they are.
    """
    return f"{{{{#invoke:{MODULE}|build|{wiki_label(version)}}}}}\n"


def write_pair(root: Path, old: str, new: str, mode: str) -> Path:
    """Record which two builds the tree at `root` is the difference between.

    A changelog page is titled with the **newer** build alone, so nothing in
    the tree can say what it was compared against. An upload that cannot say
    what it is about to publish is one nobody can meaningfully confirm, and the
    confirmation is the point.

    Args:
        root: The changes tree's own directory -- ``wikitext/changes/``.
        old: The earlier build.
        new: The later one, which is the version the pages are titled under.
        mode: How the two were compared, from `store.report`.
    """
    root.mkdir(parents=True, exist_ok=True)
    path = root / PAIR
    path.write_text(
        json.dumps({"old": old, "new": new, "compared": mode}, indent=2) + "\n",
        encoding="utf-8",
    )
    return path


def empty(root: Path) -> list[str]:
    """Take every page a previous comparison left, so a run starts clean.

    **A run's output is what that run produced, and nothing else.** The tree is
    named for the *newer* build alone, so every comparison ending at 1.21 writes
    into `1.21/wikitext/changes` whatever it compared or how -- and a page the
    last run wrote is only overwritten when this run happens to write the same
    one. Left alone, a page a run no longer produces survives indefinitely in a
    directory `wiki-upload` reads by listing.

    The size of it: `wiki-changes 1.20d 1.21 --at-the-time` writes 24 pages and
    the same pair re-derived writes 13, so 11 stay on disk -- all 232 bubbles,
    all 273 cards, 400 items -- and an upload publishes them as 1.21's news when
    they are this project's own models moving.

    The records are kept: `_pair.json` is rewritten by the caller immediately,
    and `_uploaded.json` is what was last published, which nothing regenerates.

    Returns:
        The page names removed, in sorted order, so a run can say what it
        cleared rather than doing it silently.
    """
    if not root.is_dir():
        return []
    taken = sorted(
        str(path.relative_to(root).with_suffix("")).replace("\\", "/")
        for path in root.rglob("*.txt")
    )
    for path in root.rglob("*.txt"):
        path.unlink()
    # Directories the pages sat in, emptied by the above. Deepest first, so a
    # category holding only an emptied world goes too.
    for path in sorted(root.rglob("*"), key=lambda one: -len(one.parts)):
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    return taken


def read_mode(root: Path) -> str | None:
    """How the tree at `root` was compared, or None where nothing recorded it.

    None for a tree written before the record existed, which is not the same as
    a tree that recorded an answer -- the caller decides what to do about not
    knowing, and refusing to publish is a different decision from refusing to
    publish something known to be wrong.
    """
    path = root / PAIR
    if not path.is_file():
        return None
    found = json.loads(path.read_text(encoding="utf-8"))
    mode = found.get("compared")
    return str(mode) if mode else None


def read_pair(root: Path) -> tuple[str, str] | None:
    """The pair a written tree is of, or None where nothing recorded one.

    None rather than a guess: a tree written before this record existed is a
    real case, and a confirmation that names the wrong build is worse than one
    that names only the version it is writing to.
    """
    path = root / PAIR
    if not path.is_file():
        return None
    found = json.loads(path.read_text(encoding="utf-8"))
    old, new = found.get("old"), found.get("new")
    return (old, new) if old and new else None


def _bold(text: str, depth: int, drawn: SubjectKind | None = None) -> str:
    """A heading, with the thing it names drawn beside it where one can be.

    `Detonation` is a talent, and a page that can put its icon there and link
    its page is doing for a heading what :func:`_drawn` does for a sentence.

    The heading stays the name in words -- the template draws the file and links
    the page under that same name -- so a talent the wiki holds no picture for
    reads as a red link rather than as nothing, which is exactly the page an
    editor should be told about.
    """
    said = _plain(text)
    drawing = DRAWN.get(drawn) if drawn else None
    if drawing:
        said = template.inline(drawing, said)
    return template.inline("patchnote/bold", said, depth) + "\n"


def _plain(text: str) -> str:
    """A sentence written for a terminal, as a wiki page can carry it."""
    return _MARKDOWN.sub("", text)


def _field(line: FieldLine, depth: int, repository: str = "") -> str:
    """One field, before and after.

    A note is a remark about the field rather than a value of it -- how many
    more elements changed than are listed -- so it is written as a label and
    not pushed through the two value columns, where it would read as a change
    from nothing to nothing.

    **A field holding a structure is written as the structure, never as the
    structure's JSON.** Where the comparison has opened the value, the line's
    own value is that JSON and the lines under it are the same fact said
    usefully, so only the lines under it are written.

    **A bare number goes through the wiki's own template for its field**, which
    is what the repository is carried down here for: which template a value
    takes is a property of the field, and two repositories can hold a field of
    one name meaning two different things. :mod:`wiki.numbers` is where that is
    written down, and a field nobody has written down is published as it is.
    """
    if line.note:
        return _bold(line.label, depth)
    if line.inside:
        out = _bold(line.label, depth, line.drawn)
        return out + "".join(
            _field(nested, depth + 1, repository) for nested in line.inside
        )
    return (
        template.inline(
            "patchnote",
            line.label,
            _shown(line.before, line.subject[0], repository, line.label),
            _shown(line.after, line.subject[1], repository, line.label),
            depth,
        )
        + "\n"
    )


def _shown(value: str, subject: Subject | None, repository: str, label: str) -> str:
    """One side of a line: drawn where it names a thing, wrapped where it is a figure.

    **Never both.** A side is a sentence about a thing or it is a number, and
    the two answers are exclusive. :func:`numbers.wrapped` hands back whatever
    is not a bare number, so a drop's ``1100000x Glowfish Tail (0.001)`` keeps
    its drawing and a monster's health gets its template.
    """
    said = _side(value)
    drawn = _drawn(said, subject)
    if drawn != said:
        return drawn
    return numbers.wrapped(repository, label, said)


def _drawn(said: str, subject: Subject | None) -> str:
    """One side of a sentence, with the thing it is about drawn as itself and
    its odds as a chance.

    The differ writes ``1100000x Glowfish Tail (0.001)`` for every renderer and
    says separately which run of that sentence is drawable and what sort of
    thing it is. Here that run becomes the wiki's own template for its kind, in
    the place it already sits, so the line reads as a picture and a link rather
    than as a name a reader has to go and look up.

    **The drawing takes the subject's own argument**, which is not always the
    text it replaces: `69x Coins` is drawn by handing `Coindisplay` the number
    69, because that template says "coins" itself.

    **Each side is drawn from its own subject**, since a drop whose item moved
    names a different thing either side of the arrow. And the run is replaced
    **once, where it appears** -- substituting a name that is also an ordinary
    word, and some are, would rewrite the sentence around it.
    """
    if subject is None:
        return said
    if subject.odds and said.endswith(subject.odds):
        # Odds are a probability: the wiki's chance template draws them, "1 in N".
        said = said[: -len(subject.odds)] + f" ({template.inline(CHANCE, subject.chance)})"
    if not subject.shown or subject.kind is None:
        return said
    drawn = DRAWN.get(subject.kind)
    if not drawn or subject.shown not in said:
        return said
    return said.replace(
        subject.shown, template.inline(drawn, subject.argument), 1
    )


def _side(value: str) -> str:
    """One side of a change, as the wiki's own template wants it.

    A row that arrived or vanished whole has nothing on one side, and the
    template strikes through whatever it is given: `--` comes out as a crossed
    out `--`, which reads as `==` and appears on every line of every new row.
    Given nothing to strike through it writes nothing, which is what a side
    that does not exist should look like.

    **A space, not an empty string.** `{{patchnote|Bonus||+0.1 sec|3}}` runs two
    pipes together and reads as a missing parameter rather than an empty one --
    and the same goes for a side the game itself left blank, which is not the
    absent side but looks identical once written.
    """
    return " " if value == ABSENT or not value else value


#: The wiki's own template for drawing a row's heading, by the namespace its
#: name is in. Each takes a display name, draws the file the wiki holds for it
#: and links the page. There is one per namespace and no more: 52 ids are in
#: both, so which to reach for is read from a repository's own declaration and
#: never guessed from a name.
DISPLAY = {
    NameSource.ITEM: "ItemDisplay",
    NameSource.MONSTER: "MonsterDisplay",
}

#: The wiki's template for a probability, drawn "1 in N" with the percentage on hover.
CHANCE = "Chancedisplay"

#: The wiki's own template for drawing what a *sentence* is about. Money is why
#: this is not the same map as :data:`DISPLAY`: a coin drop names nothing, and
#: `Coindisplay` takes the amount and draws the denominations it comes to --
#: which is what the quest pages have always written for a coin reward.
DRAWN = {
    SubjectKind.Item: "ItemDisplay",
    SubjectKind.Monster: "MonsterDisplay",
    SubjectKind.Coins: "Coindisplay",
    SubjectKind.Talent: "TalentDisplay",
}


def _display(row: RowLine, names: NameSource | None) -> str:
    """A row's name, drawn as the thing it names.

    A template call is what turns a column of names into something a reader
    scans rather than reads. Two things keep it from asking for a picture that
    cannot exist:

    * only where the repository's own declaration says which namespace its keys
      are in. A repository keyed by neither gets its name as it stands.
    * only the row's **display name**. Where the game ships none the heading
      falls back to the internal key, and the wiki files nothing under
      `EquipmentHats141`.

    **A subject whose picture the wiki has not drawn is left to render as a red
    link.** Seven of eleven item rows have one on 1.20b -> 1.20c and the four
    that do not are the new items -- so the page announcing a thing nobody has
    drawn is exactly where an editor should be told. Monsters are further
    behind: of the 384 the game defines, 185 have an `Idle.gif` and 275 have a
    page at all.
    """
    drawn = DISPLAY.get(names) if names else None
    if drawn and row.title:
        return template.inline(drawn, row.title)
    return row.title or row.key


def _row(
    row: RowLine,
    depth: int = ROW,
    names: NameSource | None = None,
    heading: str = "",
    repository: str = "",
) -> str:
    """One row: its name, then its fields under the values they sit inside.

    Named the way a reader knows it and not the way the export is keyed. The
    app's changelog shows both -- `Lucky Candle  (Quest111)` -- because a
    reader there is checking this project's own data; a wiki reader is not.

    **A row the section already names is not named twice.** Where a model says
    its rows are their own sections -- `Meta.kind` naming the same field as
    `Meta.title` -- the heading has said it, and the fields move up into the
    space the second copy was taking.

    **`RowLine.hidden` is not written here**, and that is the same distinction.
    The count exists so that a field left out cannot be left out silently, and
    the party who needs to know is this project: the terminal, the markdown and
    the app
    all print it, and the app says outright that the model left it out. On a
    published patch note it is a sentence about this project's own
    bookkeeping -- a reader is told a number of fields exist that they are not
    being shown, which they can do nothing with.
    """
    shown = _display(row, names)
    named = bool(heading) and shown == heading
    out = "" if named else _bold(shown, depth)
    at = depth if named else depth + 1
    for where, lines in row.groups:
        if where:
            out += _bold(where, at)
            out += "".join(_field(one, at + 1, repository) for one in lines)
            continue
        out += "".join(_field(one, at, repository) for one in lines)
    return out


def _table(
    heading: str,
    rows: list[RowLine],
    names: NameSource | None = None,
    repository: str = "",
) -> str:
    """One table: a heading, its rows, and the marker that closes it."""
    if not rows:
        return ""
    out = template.inline("patchnote/head", f"changed={heading}") + "\n"
    out += "".join(
        _row(one, names=names, heading=heading, repository=repository)
        for one in rows
    )
    return out + "|}\n\n"


def _sections(
    title: str,
    rows: list[RowLine],
    names: NameSource | None = None,
    repository: str = "",
) -> str:
    """One column's rows, in a table per sort of thing they are.

    The reference groups a page's changed rows by the kind of thing each one
    is -- `Pendant`, `Card`, `Ore` -- rather than putting fifty unlike rows
    under one heading. That kind is a fact about the row which the model
    declares through ``Meta.kind``; a repository whose model declares none has
    rows that are all one sort, and they keep a single table under the
    repository's own title.

    Groups come out in the order the rows do, which is the game's order, so a
    heading keeps the place the game gives the first row under it.

    **A heading says nothing about which column it is in**, because the column
    has already said it: the two ``div``s carry `==Changes==` and `==New==`
    above them. `Exclusive Pets` heading a table on each side is one banner with
    both a changed companion and a new one, which is what a reader is looking
    at. The removed table is the one exception and it earns it -- Changes and
    Removed share the left ``div``, so only there do two tables need telling
    apart.
    """
    if not any(row.group for row in rows):
        return _table(title, rows, names, repository)
    grouped: dict[str, list[RowLine]] = {}
    for row in rows:
        grouped.setdefault(row.group or title, []).append(row)
    return "".join(
        _table(heading, found, names, repository)
        for heading, found in grouped.items()
    )


def page_text(page: Page) -> str:
    """One repository's changes, as the two-column page.

    **A changed row with nothing left to show is not listed.** Its every change
    was in a field this page does not print, so a heading with nothing under it
    would say that something happened and refuse to say what -- which is the
    fault `_new_fields` refuses, arriving from the other direction.
    On 1.19 -> 1.20 that is four rows: an enemy whose navigation moved, a map,
    a tome line and a game attribute.

    A row that **arrived or vanished** keeps its heading whatever else it has.
    That it exists at all is the news, and the count of what was left out
    reaches the app and the terminal, which is where somebody would go asking.

    **A collapse note is not written here either**, on the same rule as
    `RowLine.hidden`: `19 rows changed only in Members. It rose by 3.` is a
    remark about rows this page does not list, and a page that will not show a
    thing does not comment on it. The note reaches the terminal, the markdown
    and the app, where the rows it stands in for are shown.
    """
    changed = [one for one in page.rows if one.kind == "changed" and one.fields]
    removed = [one for one in page.rows if one.kind == "removed"]
    added = [one for one in page.rows if one.kind == "added"]

    names = style_for(page.slug).names
    left = _sections(page.title, changed, names, page.slug)
    left += _table(f"{page.title} -- removed", removed, names, page.slug)
    right = _sections(page.title, added, names, page.slug)

    return OPEN + "==Changes==\n" + left + BETWEEN + "==New==\n" + right + CLOSE


def unpublished() -> frozenset[str]:
    """Repositories the maintainer has decided get no page.

    Read here rather than at the override loader so it can be checked against
    the registry: a repository renamed and not renamed in the file would
    otherwise start publishing again in silence, which is the failure this
    project's first principle is about.

    Raises:
        KeyError: If the file names a repository that does not exist.
    """
    excluded = overrides.unpublished_repositories() | source_names()
    known = {repo.__name__ for repo in all_repositories()}
    unknown = excluded - known
    if unknown:
        raise KeyError(
            f"overrides/layout/changelog_pages.toml excludes "
            f"{sorted(unknown)}, which no repository is called. A repository "
            f"renamed here and not there publishes again without saying so."
        )
    return excluded


def pages(patch: PatchPages) -> list[tuple[str, str]]:
    """Every repository that changed and publishes, by its filed path.

    Returns:
        ``(<category>/<RepoName>, text)`` pairs. A repository that did not
        change gets no page at all: a page existing is what says something
        happened. One the maintainer has excluded gets none either -- see
        :func:`unpublished`.
    """
    excluded = unpublished()
    return [
        (f"{one.category}/{one.slug}" if one.category else one.slug, page_text(one))
        for one in patch.data
        if (one.rows or one.notes) and one.slug not in excluded
    ]
