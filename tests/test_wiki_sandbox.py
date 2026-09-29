"""The sandbox survey: every page listed, and each refusal marked."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.wiki import sandbox
from idleonwikibot.core.wiki.client import Wiki

ROOT = "User:Maintainer/sandbox"


@dataclass
class SandboxWiki(Wiki):
    """Answers the survey's queries from its fields; refuses every write."""

    records: dict[str, dict[str, Any]] = field(default_factory=dict)
    cargo: dict[str, list[str]] = field(default_factory=dict)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        assert not post and upload is None, "the survey wrote to the wiki"
        if data["action"] == "cargotables":
            return {"cargotables": sorted(self.cargo)}
        if data["action"] == "cargoquery":
            pages = self.cargo[data["tables"]]
            return {"cargoquery": [{"title": {"page": page}} for page in pages]}
        if data.get("list") == "allpages":
            subpages = [{"title": t} for t in self.records if t.startswith(ROOT + "/")]
            return {"query": {"allpages": subpages}}
        titles = data["titles"].split("|")
        if data.get("prop") == "revisions":
            # The one unnamed author of `items` is an imported revision.
            revisions = [{"user": "imported>Maintainer"}, {"user": "Maintainer"}]
            return {"query": {"pages": {"1": {"title": titles[0], "revisions": revisions}}}}
        return {"query": {"pages": {str(i): self.records[t] for i, t in enumerate(titles)}}}


def _record(title: str, *editors: str, **extra: Any) -> dict[str, Any]:
    return {
        "title": title,
        "ns": 2,
        "length": 120,
        "revisions": [{"user": editors[-1], "timestamp": "2026-01-02T03:04:05Z"}],
        "contributors": [{"name": one} for one in editors],
        **extra,
    }


def _survey() -> list[sandbox.SandboxPage]:
    wiki = SandboxWiki(
        "https://example.invalid/api.php",
        records={
            ROOT: _record(ROOT, "Maintainer"),
            f"{ROOT}/Old": _record(f"{ROOT}/Old", "Maintainer"),
            f"{ROOT}/quests": _record(f"{ROOT}/quests", "Maintainer", "Kiokurashi"),
            f"{ROOT}/Fishing": _record(
                f"{ROOT}/Fishing", "Maintainer", linkshere=[{"title": "User:Wekhter/sandbox"}]
            ),
            f"{ROOT}/items": _record(f"{ROOT}/items", "Maintainer", anoncontributors=1),
        },
        cargo={"NormalDropTables": [f"{ROOT}/Fishing"] * 14, "Other": []},
    )
    wiki.account = "Maintainer"
    return sandbox.survey(wiki)


def test_every_page_is_listed_the_root_included() -> None:
    assert [page.title for page in _survey()] == [
        ROOT,
        f"{ROOT}/Old",
        f"{ROOT}/quests",
        f"{ROOT}/Fishing",
        f"{ROOT}/items",
    ]


def test_each_refusal_is_marked_and_the_rest_may_go() -> None:
    status = {page.title.rsplit("/", 1)[-1]: page.status for page in _survey()}
    assert status["sandbox"] == "root, never deleted"
    assert status["Old"] == "may be deleted"
    assert "Kiokurashi" in status["quests"]
    assert "Wekhter" in status["Fishing"]
    assert status["items"] == "may be deleted"


def test_cargo_rows_and_imported_revisions_are_shown() -> None:
    # Deleting a page that calls a store template removes its rows, so the
    # count is shown before anybody chooses.
    pages = {page.title.rsplit("/", 1)[-1]: page for page in _survey()}
    assert pages["Fishing"].cargo == {"NormalDropTables": 14}
    assert pages["items"].imported


def test_a_named_page_the_client_refuses_is_marked_apart() -> None:
    text = sandbox.render(_survey(), {f"{ROOT}/Old", f"{ROOT}/quests"})
    marks = {line.rsplit(" -- ", 1)[0].split()[-1]: line[:2] for line in text.splitlines()[1:]}
    assert marks[f"{ROOT}/Old"] == "D "
    assert marks[f"{ROOT}/quests"] == "! "
    assert marks[f"{ROOT}/items"] == "  "
