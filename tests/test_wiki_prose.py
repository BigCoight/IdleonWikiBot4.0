"""Reading the wiki's own prose: what is kept, what is reported, what is refused.

Three of these are about a public wiki other people write on, and they are
pinned here rather than left to the shape of a command:

- **nothing edits the wiki**, and no path through the read reaches the client's
  write or its login;
- **absent and empty stay different answers**, because a quest nobody has
  written a note for and a quest somebody looked at render differently;
- **no value loses its first character**, which the last scrape's
  ``str.strip("$$NEWLINE$$")`` did to every value beginning with ``$``, ``N``,
  ``E``, ``W``, ``L`` or ``I``, at a cost of 37 repairs.
"""

from __future__ import annotations

import ast
import json
import tomllib
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

import pytest

from idleonwikibot.core.wiki import parse, prose, prose_file, scrape, template
from idleonwikibot.core.wiki.client import Wiki, WikiError
from idleonwikibot.core.wiki.npc import quest_row
from idleonwikibot.core.wiki.prose_drift import Change, classify
from idleonwikibot.core.wiki.read_client import BATCH
from idleonwikibot.core.wiki.scrape import Outcome, PageProse, Target
from idleonwikibot.repos._core.overrides import load

#: A page of the shape the wiki's NPC pages have, small enough to read.
NPC_PAGE = """\
{{npc
|world=Blunder Hills
|location=Froggy Fields
|notes=[[Bill Brr]] is in the [[Worlds#Overpass|Overpass of Sound]].
}}
{{Quest/head}}
{{Quest|name=Coin Shenanigans
|text=Go get coins
|notes=Stand still and the coin will bounce to you.
}}
{{Quest|name=Have a Candy
|text=Eat it
|notes=
}}
{{Quest|name=Laughin' Amphibian
|text=Kill it
|notes= 
}}
{{Quest|name=The Spores are a Bore
|text=Pick them
}}
|}
"""


class FakeAnswer:
    """One canned HTTP answer, shaped like what `urlopen` returns."""

    def __init__(self, body: dict[str, Any]) -> None:
        self._body = body

    def read(self) -> bytes:
        return json.dumps(self._body).encode("utf-8")


class FakeOpener:
    """A wiki that answers from a dictionary and refuses to be written to."""

    def __init__(self, pages: Mapping[str, str | None]) -> None:
        self.pages = pages
        self.asked: list[list[str]] = []

    @contextmanager
    def open(self, request: Any, timeout: int = 0) -> Iterator[FakeAnswer]:
        if request.data is not None:
            raise AssertionError("the read path posted to the wiki")
        query = parse_qs(urlparse(request.full_url).query)
        titles = query["titles"][0].split("|")
        self.asked.append(titles)
        yield FakeAnswer(_answer(titles, self.pages))


def _answer(titles: Sequence[str], pages: Mapping[str, str | None]) -> dict[str, Any]:
    """The shape MediaWiki answers a batched `titles=` query in."""
    found: dict[str, Any] = {}
    for at, title in enumerate(titles):
        if title not in pages:
            found[str(-at - 1)] = {"title": title, "missing": ""}
            continue
        text = pages[title]
        if text is None:
            found[str(-at - 1)] = {"title": title, "missing": ""}
            continue
        found[str(at + 1)] = {
            "title": title,
            "revisions": [{"slots": {"main": {"*": text}}}],
        }
    return {"batchcomplete": "", "query": {"pages": found}}


class TestNothingEditsTheWiki:
    def test_the_read_path_never_calls_the_client_that_writes(self) -> None:
        # The client can log in and edit a public wiki. Reading needs neither,
        # so a read that reaches one is a bug nobody would see until a page had
        # already changed, and the modules are checked rather than trusted.
        forbidden = {"edit", "log_in", "credentials"}
        for module in (
            "idleonwikibot/core/wiki/scrape.py",
            "idleonwikibot/core/wiki/prose_file.py",
            "idleonwikibot/core/wiki/prose_drift.py",
            "idleonwikibot/core/cli/wiki_prose.py",
        ):
            tree = ast.parse(Path(module).read_text(encoding="utf-8"))
            called = {
                node.func.attr
                for node in ast.walk(tree)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
            }
            assert not called & forbidden, module

    def test_a_whole_scrape_posts_nothing(self, tmp_path: Path) -> None:
        # A GET cannot change a page and a POST is how every write is sent, so
        # the opener refuses any request carrying a body.
        opener = FakeOpener({"Bill Brr": NPC_PAGE})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        reads = scrape.read_pages(
            wiki,
            [Target("npc", "Bill Brr", "Bill Brr")],
            scrape.Cache(tmp_path),
            pause=0,
        )
        assert [one.outcome for one in reads] == [Outcome.READ]

    def test_the_client_holds_no_token_after_a_read(self, tmp_path: Path) -> None:
        wiki = Wiki("https://example.invalid/api.php", _opener=FakeOpener({}))
        scrape.read_pages(
            wiki, [Target("npc", "X", "X")], scrape.Cache(tmp_path), pause=0
        )
        with pytest.raises(WikiError, match="not logged in"):
            wiki.edit("X", "text", "summary")


class TestAbsentAndEmptyAreDifferentAnswers:
    def test_a_quest_nobody_wrote_about_renders_a_space_and_one_somebody_did_not(
        self,
    ) -> None:
        # These are the two claims the file exists to keep apart. If they render
        # the same, the page silently says every unwritten note was checked.
        held = prose.Prose(title="X", notes="", quests={"looked at": ""})
        assert held.quest_note("looked at") == ""
        assert held.quest_note("nobody wrote") == prose.UNWRITTEN
        rendered = template.parameters(
            [("notes", held.quest_note("nobody wrote"))], always=("notes",)
        )
        assert rendered == "|notes= \n"
        assert (
            template.parameters(
                [("notes", held.quest_note("looked at"))], always=("notes",)
            )
            == "|notes=\n"
        )

    def test_the_two_reach_the_quest_row_differently(self) -> None:
        held = prose.Prose(title="X", notes="", quests={"looked at": ""})
        looked = quest_row(_quest("looked at"), held, _source())
        unwritten = quest_row(_quest("nobody wrote"), held, _source())
        assert "|notes=\n" in looked
        assert "|notes= \n" in unwritten

    def test_a_page_records_the_blank_it_actually_carries(self) -> None:
        # Three of the four things a live row can say mean nobody wrote a note,
        # and only one means somebody looked. Folding them would turn every
        # unwritten note into a checked one.
        assert prose_file.recorded("") is True
        assert prose_file.recorded("a note") is True
        assert prose_file.recorded(None) is False
        assert prose_file.recorded(" ") is False

    def test_a_scrape_reads_a_missing_parameter_apart_from_an_empty_one(self) -> None:
        found = scrape.prose_of(NPC_PAGE, "npc")
        assert found is not None
        assert found.quests["Have a Candy"] == ""
        assert found.quests["Laughin' Amphibian"] == " "
        assert found.quests["The Spores are a Bore"] is None

    def test_two_blanks_that_disagree_are_a_difference_and_not_a_match(self) -> None:
        assert classify("", " ") is Change.PRESENCE
        assert classify(" ", " ") is Change.SAME


class TestNoValueLosesItsFirstCharacter:
    #: The characters `str.strip("$$NEWLINE$$")` ate, plus the ones TOML itself
    #: can eat off the front of a value.
    LEADING = ["$", "N", "E", "W", "L", "I", " ", "\n", '"', "\\", "\t", "#", "["]

    @pytest.mark.parametrize("first", LEADING)
    def test_a_value_beginning_with_it_reads_back_whole(
        self, first: str, tmp_path: Path
    ) -> None:
        # `str.strip` takes its argument as a set of characters, so the last
        # scrape truncated every value starting with one of $NEWLI. It cost 37
        # repairs, and nothing but reading the file back proves it did not
        # happen again.
        value = f"{first}EWLINE$$ and a [[link|piped]] {{{{Template|x}}}}"
        path = tmp_path / "one.toml"
        prose_file.write(
            path, {"npc": [prose_file.Entry(key="X", notes=value, quests={"q": value})]}
        )
        read = tomllib.loads(path.read_text(encoding="utf-8"))
        assert read["npc"][0]["notes"] == value
        assert read["npc"][0]["quests"][0]["notes"] == value

    def test_a_multi_line_value_keeps_its_first_line(self, tmp_path: Path) -> None:
        # TOML drops the newline straight after a `\"\"\"`, so a value that
        # begins with one loses a character to the delimiter rather than to a
        # strip. Same damage, different cause.
        value = "\nNEWLINE first, then\n\nmore"
        path = tmp_path / "one.toml"
        prose_file.write(path, {"npc": [prose_file.Entry(key="X", notes=value)]})
        assert tomllib.loads(path.read_text(encoding="utf-8"))["npc"][0]["notes"] == value

    def test_a_value_that_did_not_round_trip_stops_the_write(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # The guard is the point of the check, so it is proved to fire rather
        # than assumed. A damaged scrape is worse than no scrape: the damage
        # looks exactly like an edit somebody made.
        monkeypatch.setattr(prose_file, "_escaped", lambda value, **_: value[1:])
        path = tmp_path / "one.toml"
        with pytest.raises(prose_file.NotRoundTripped):
            prose_file.write(
                path, {"npc": [prose_file.Entry(key="X", notes="NEWLINE")]}
            )
        assert not path.exists()

    def test_the_committed_file_reads_back_as_it_was_written(self) -> None:
        # Every value in the file on disk goes back through the renderer and has
        # to come out identical. A value that ever lost a character is repaired
        # by reading the live page, never by guessing the letter.
        held = load("wiki_prose")
        sections = {
            name: [
                prose_file.Entry(
                    key=str(entry["name"]),
                    notes=entry.get("notes"),
                    quests={
                        str(one["name"]): str(one["notes"])
                        for one in entry.get("quests", [])
                    },
                )
                for entry in rows
            ]
            for name, rows in held.items()
        }
        text = prose_file.render(sections)
        assert tomllib.loads(text) == held


class TestReadingIsOneRequestForFiftyPages:
    def test_a_batch_asks_once_for_every_page(self, tmp_path: Path) -> None:
        pages = {f"Page {at}": f"{{{{InfoItem|notes=note {at}}}}}" for at in range(120)}
        opener = FakeOpener(pages)
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        targets = [Target("item", f"Key {at}", f"Page {at}") for at in range(120)]
        reads = scrape.read_pages(wiki, targets, scrape.Cache(tmp_path), pause=0)
        assert [len(one) for one in opener.asked] == [BATCH, BATCH, 20]
        assert all(one.outcome is Outcome.READ for one in reads)

    def test_a_second_run_asks_for_nothing(self, tmp_path: Path) -> None:
        # A cache that does not spare the second run is a cache nobody benefits
        # from, and this wiki is somebody else's server.
        opener = FakeOpener({"Page": "{{InfoItem|notes=a note}}"})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        targets = [Target("item", "Key", "Page")]
        cache = scrape.Cache(tmp_path)
        scrape.read_pages(wiki, targets, cache, pause=0)
        again = scrape.read_pages(wiki, targets, cache, pause=0)
        assert len(opener.asked) == 1
        assert again[0].prose == PageProse(notes="a note")

    def test_two_things_sharing_a_page_are_asked_for_once(self, tmp_path: Path) -> None:
        # Two items have shared a display name, so two keys reach one page.
        opener = FakeOpener({"Page": "{{InfoItem|notes=a note}}"})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        targets = [Target("item", "One", "Page"), Target("item", "Two", "Page")]
        reads = scrape.read_pages(wiki, targets, scrape.Cache(tmp_path), pause=0)
        assert opener.asked == [["Page"]]
        assert [one.target.key for one in reads] == ["One", "Two"]

    def test_asking_for_more_than_the_limit_is_refused(self) -> None:
        wiki = Wiki("https://example.invalid/api.php", _opener=FakeOpener({}))
        with pytest.raises(WikiError, match="is the limit"):
            wiki.read_many([f"Page {at}" for at in range(BATCH + 1)])

    def test_a_page_that_does_not_exist_is_not_a_page_with_no_prose(
        self, tmp_path: Path
    ) -> None:
        # A page to create and a page with nothing to say are different answers,
        # and writing an empty entry for the first claims somebody looked.
        opener = FakeOpener({"There": "{{InfoItem|notes=a note}}"})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        targets = [Target("item", "A", "There"), Target("item", "B", "Not there")]
        reads = scrape.read_pages(wiki, targets, scrape.Cache(tmp_path), pause=0)
        assert [one.outcome for one in reads] == [Outcome.READ, Outcome.MISSING]
        assert reads[1].prose is None

    def test_a_redirect_is_not_read_as_a_page_with_no_infobox(
        self, tmp_path: Path
    ) -> None:
        opener = FakeOpener({"Here": "#REDIRECT [[There]]"})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        reads = scrape.read_pages(
            wiki, [Target("item", "A", "Here")], scrape.Cache(tmp_path), pause=0
        )
        assert reads[0].outcome is Outcome.REDIRECT


class TestReadingOnePageBack:
    def test_a_pipe_inside_a_link_does_not_start_a_parameter(self) -> None:
        # Splitting on the character alone cuts `[[Worlds#D3|Hideout]]` in half
        # and turns one paragraph into two parameters, one of which is not one.
        found = scrape.prose_of(NPC_PAGE, "npc")
        assert found is not None
        assert found.notes == "[[Bill Brr]] is in the [[Worlds#Overpass|Overpass of Sound]]."

    def test_a_template_matches_the_way_mediawiki_matches_it(self) -> None:
        # The first letter is either case on the wiki and the rest is not, so
        # `{{Npc}}` is the same template and `{{npcs}}` is a different one.
        assert parse.calls("{{Npc|a=1}}", "npc") == ["Npc|a=1"]
        assert parse.calls("{{npcs|a=1}}", "npc") == []

    def test_a_call_that_never_closes_is_raised_rather_than_swallowed(self) -> None:
        # Taking the rest of the article as the call's body would put the whole
        # page in a parameter and read as a paragraph somebody wrote.
        with pytest.raises(parse.Unbalanced):
            parse.calls("{{npc\n|notes=text", "npc")

    def test_an_unreadable_page_is_recorded_and_does_not_stop_the_run(
        self, tmp_path: Path
    ) -> None:
        opener = FakeOpener({"Bad": "{{npc\n|notes=x", "Good": "{{npc|notes=y}}"})
        wiki = Wiki("https://example.invalid/api.php", _opener=opener)
        targets = [Target("npc", "A", "Bad"), Target("npc", "B", "Good")]
        reads = scrape.read_pages(wiki, targets, scrape.Cache(tmp_path), pause=0)
        assert [one.outcome for one in reads] == [Outcome.UNREADABLE, Outcome.READ]
        assert reads[0].reason

    def test_the_trailing_newline_of_a_parameter_line_is_not_part_of_its_value(
        self,
    ) -> None:
        assert parse.parameters("npc\n|notes=\n") == {"notes": ""}
        assert parse.parameters("npc\n|notes= \n") == {"notes": " "}


class TestWhatKindOfDifferenceItIs:
    def test_a_renamed_template_is_not_reported_as_a_rewrite(self) -> None:
        # The wiki renamed one template across hundreds of pages. Counting each
        # of those as somebody's rewrite buries the handful that are.
        assert (
            classify("a {{ItemDisplay|Key}} b", "a {{CraftReq|Key}} b")
            is Change.TEMPLATE
        )

    def test_line_breaks_alone_are_their_own_kind(self) -> None:
        assert classify("one\n\ntwo", "one two") is Change.WHITESPACE

    def test_prose_the_wiki_no_longer_has_is_reported_as_a_removal(self) -> None:
        # Keeping the wiki's version here deletes somebody's sentence, which is
        # the one kind nobody should take without seeing it.
        assert classify("", "a sentence") is Change.REMOVED
        assert classify("a sentence", " ") is Change.ADDED

    def test_a_rewrite_is_what_is_left(self) -> None:
        assert classify("one thing", "another thing") is Change.REWRITTEN


def _quest(name: str) -> Any:
    """A quest with only what `quest_row` reads off it."""

    class Quest:
        def __init__(self) -> None:
            self.name = name
            self.text = "text"
            self.difficulty = 1
            self.item_requirements: list[Any] = []
            self.custom_requirements: list[Any] = []
            self.level_requirement: int | None = None
            self.level_type: int | None = None
            self.consume_items = False
            self.rewards: list[Any] = []

    return Quest()


def _source() -> Any:
    """A source no quest in these tests reaches into."""
    return None
