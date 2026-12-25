from idleonwikibot.core.cli.wiki_build_names import moves, plan
from idleonwikibot.core.wiki.read_client import Revision


def page(text: str = "call") -> Revision:
    return Revision(revid=1, user="Bot", text=text)


def test_every_early_build_has_its_own_new_title() -> None:
    wanted = moves()
    assert wanted
    assert len(set(wanted.values())) == len(wanted)
    assert not set(wanted) & set(wanted.values())


def test_a_move_never_lands_on_a_page() -> None:
    wanted = {"Changelog/A": "Changelog/1", "Changelog/B": "Changelog/2", "Changelog/C": "Changelog/3",
              "Changelog/D": "Changelog/4", "Changelog/E": "Changelog/5"}
    live = {"Changelog/A": page(), "Changelog/B": page(), "Changelog/C": page("#REDIRECT [[Changelog/3]]"),
            "Changelog/E": page(), "Changelog/2": page("a hand page")}
    titles = {"Changelog/A/Areas/Items", "Changelog/E/Areas", "Changelog/5/Areas"}

    found = plan(wanted, live, titles)

    assert found.moves == {"Changelog/A": ("Changelog/1", 1)}
    assert found.left == {
        "new name is taken": ["Changelog/B -> Changelog/2"],
        "moved already": ["Changelog/C"],
        "no page to move": ["Changelog/D"],
        "a subpage of the new name is taken": ["Changelog/E -> Changelog/5"],
    }
