"""The names of the pages the bot sets up.

New wiki pages are named in Title Case. Fourteen predate that decision and are
expected to move; they are listed here rather than left as a rule with holes in
it, so a fifteenth cannot be added quietly.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import handover

#: Written before Title Case was settled and expected to move. **Nothing is
#: added to this list.** A page named after that decision either follows it or
#: is renamed before it goes anywhere near the wiki -- moving a page that has
#: been transcluded is a great deal more work than naming it correctly, and
#: every one of these will have to be moved by hand.
PREDATES_THE_CONVENTION = frozenset(
    {
        "Data:Companion notes",
        "Data:Gem shop",
        "Data:Gem shop notes",
        "Data:Talent notes",
        "Data:Talent tabs",
        "Data:Tome notes",
        "Template:CompanionTable/image",
        "Template:CompanionTable/row",
        "Template:GemShopTable/image",
        "Template:GemShopTable/row",
        "Template:TalentFromStore/row",
        "Template:TalentTable/icon",
        "Template:TalentTable/row",
        "Template:TomeTable/row",
    }
)

#: A module's data page. The wiki's own convention for one, lower case and all,
#: and the eight that exist are named this way.
DATA_PAGE = "data.json"

#: A module's TemplateStyles sheet. Lower case by the same convention: the
#: wiki's own is Module:Documentation/styles.css.
STYLES_PAGE = "styles.css"

#: Module:GameTable's default table titles, a module's JSON page beside its
#: data.json and named the same way (the maintainer, 2026-10-03, W26).
TITLES_PAGE = "titles.json"

#: A module's documentation. Scribunto shows Module:X/doc above the module's
#: code, and only under that name.
DOC_PAGE = "doc"


def _capitalised(title: str) -> bool:
    tail = title.split(":", 1)[1] if ":" in title else title
    words = [one for one in tail.replace("/", " ").split() if one]
    return all(
        one[0].isupper() or one[0].isdigit() or one in (DATA_PAGE, STYLES_PAGE, TITLES_PAGE, DOC_PAGE)
        for one in words
    )


def test_a_new_page_is_named_in_title_case() -> None:
    # Caught by eye twice, on `Data:Spelunking notes`, which was copied from
    # `Data:Tome notes` without noticing that one is the debt rather than the
    # pattern.
    wrong = [
        one.title
        for one in handover.read()
        if not _capitalised(one.title) and one.title not in PREDATES_THE_CONVENTION
    ]
    assert not wrong, f"named in sentence case: {', '.join(wrong)}"


def test_the_pages_that_predate_it_are_all_still_there() -> None:
    # The list is a debt, and a debt nobody can see is one nobody pays. When a
    # page here is renamed, take it out of the set in the same change; this
    # fails if the set names something the folder no longer has.
    titles = {one.title for one in handover.read()}
    assert titles >= PREDATES_THE_CONVENTION, (
        f"listed as predating the convention but not in the folder: "
        f"{', '.join(sorted(PREDATES_THE_CONVENTION - titles))}"
    )
