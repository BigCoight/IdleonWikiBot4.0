"""The upload plan: which files go, and why each skipped one is skipped.

The wiki is a dictionary here. Every refusal the brief names has its own test:
bytes the wiki holds under another name, an existing file without its own go,
and an embargoed asset. A new embargo page with no entry stops the run.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.cli import wiki_files
from idleonwikibot.core.wiki import files
from idleonwikibot.core.wiki.client import Wiki


@dataclass
class ReadOnlyWiki(Wiki):
    """Answers file and page queries from its fields; refuses every write."""

    files_held: dict[str, str] = field(default_factory=dict)
    embargo_pages: list[str] = field(default_factory=list)
    links: dict[str, list[str]] = field(default_factory=dict)

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        assert not post and upload is None, "the plan wrote to the wiki"
        if data.get("list") == "allimages":
            held = [n for n, sha1 in self.files_held.items() if sha1 == data["aisha1"]]
            return {"query": {"allimages": [{"name": n} for n in held]}}
        if data.get("list") == "allpages":
            return {"query": {"allpages": [{"title": t} for t in self.embargo_pages]}}
        titles = data["titles"].split("|")
        if data.get("prop") == "images":
            pages = {str(i): {"title": t, "images": [{"title": f} for f in self.links.get(t, [])]}
                     for i, t in enumerate(titles)}
            return {"query": {"pages": pages}}
        pages = {}
        for i, title in enumerate(titles):
            name = title.removeprefix("File:")
            if name in self.files_held:
                info = {"user": "Editor", "timestamp": "2022", "sha1": self.files_held[name]}
                pages[str(i)] = {"title": title, "imageinfo": [info]}
            else:
                pages[str(-i - 1)] = {"title": title, "missing": ""}
        return {"query": {"pages": pages}}


@pytest.fixture
def export(tmp_path: Path) -> files.ImageIndex:
    """An images export of four pictures, two sharing an exported name."""
    written = {
        "assets/data/w7B4.png": "Item/Monster Drop/Caviar.png",
        "assets/data/SailProg3.png": "_other/Sail/SailProg/SailProg3.png",
        "assets/data/Twin_a.png": "_other/A/Twin.png",
        "assets/data/Twin_b.png": "_other/B/Twin.png",
    }
    for key, path in written.items():
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(key.encode())
    (tmp_path / "_index.json").write_text(
        json.dumps({"version": "1.22", "written": written}), encoding="utf-8"
    )
    return files.ImageIndex(tmp_path)


def _wiki(**fields: Any) -> ReadOnlyWiki:
    return ReadOnlyWiki("https://example.invalid/api.php", **fields)


def _sha1(key: str) -> str:
    return hashlib.sha1(key.encode()).hexdigest()


COMPANIONS = files.Embargo("Companions", False, ("w7b*",))


class TestMatching:
    def test_a_scenery_animation_is_an_asset_by_its_name(self, tmp_path: Path) -> None:
        animation = tmp_path / files.SCENERY_EXPORT / "Scenery3" / "Summz.gif"
        animation.parent.mkdir(parents=True)
        animation.write_bytes(b"GIF89a")
        index: dict[str, object] = {"version": "1.25", "written": {}}
        (tmp_path / "_index.json").write_text(json.dumps(index), encoding="utf-8")
        found = files.ImageIndex(tmp_path).asset(f"{files.SCENERY}Summz", "Summoning Stone.gif")
        assert (found.name, found.path) == ("Summoning Stone.gif", animation)

    def test_a_scenery_animation_answers_to_its_underscored_name(self, tmp_path: Path) -> None:
        animation = tmp_path / files.SCENERY_EXPORT / "Scenery3" / "Research Desk.gif"
        animation.parent.mkdir(parents=True)
        animation.write_bytes(b"GIF89a")
        assert files.scenery_animations(tmp_path)[f"{files.SCENERY}Research_Desk"] == animation.relative_to(tmp_path).as_posix()

    def test_a_name_matches_its_exported_name(self, export: files.ImageIndex) -> None:
        assert export.named("File:Caviar.png").source == "assets/data/w7B4.png"

    def test_a_name_matches_its_internal_name(self, export: files.ImageIndex) -> None:
        assert export.named("SailProg3.png").source == "assets/data/SailProg3.png"

    def test_two_assets_under_one_name_are_not_guessed_between(
        self, export: files.ImageIndex
    ) -> None:
        # Choosing either would upload a picture under a name that may be the
        # other one's; the wiki then shows the wrong thing with nothing saying so.
        found = export.named("Twin.png")
        assert found.path is None and "2 assets" in found.problem

    def test_a_name_no_asset_carries_is_reported(self, export: files.ImageIndex) -> None:
        assert export.named("Nothing.png").path is None


class TestRefusals:
    def test_bytes_the_wiki_holds_under_another_name_are_skipped(
        self, export: files.ImageIndex
    ) -> None:
        wiki = _wiki(files_held={"SailProg 3 old.png": _sha1("assets/data/SailProg3.png")})
        [judged] = files.plan(wiki, [export.named("SailProg3.png")], [], set())
        assert judged.action is files.Action.DUPLICATE
        assert "SailProg 3 old.png" in judged.detail

    def test_an_existing_file_is_skipped_without_its_own_go(
        self, export: files.ImageIndex
    ) -> None:
        wiki = _wiki(files_held={"SailProg3.png": "0" * 40})
        [judged] = files.plan(wiki, [export.named("SailProg3.png")], [], set())
        assert judged.action is files.Action.EXISTS
        assert "Editor" in judged.detail

    def test_an_existing_file_named_for_a_new_version_is_planned_as_one(
        self, export: files.ImageIndex
    ) -> None:
        wiki = _wiki(files_held={"SailProg3.png": "0" * 40})
        [judged] = files.plan(wiki, [export.named("SailProg3.png")], [], {"SailProg3.png"})
        assert judged.action is files.Action.NEW_VERSION

    def test_an_embargoed_asset_is_skipped_by_its_internal_name(
        self, export: files.ImageIndex
    ) -> None:
        # `Caviar.png` says nothing about World 7; `w7B4.png` does. The pattern
        # is matched against both names.
        [judged] = files.plan(_wiki(), [export.named("Caviar.png")], [COMPANIONS], set())
        assert judged.action is files.Action.EMBARGOED
        assert judged.detail == "Companions"

    def test_an_embargoed_generated_file_is_skipped_by_its_name(self, tmp_path: Path) -> None:
        # A GIF cut from a sheet has no asset name of its own: the wiki name is
        # what the embargo matches.
        (tmp_path / "Ancientfish Idle.gif").write_bytes(b"GIF89a")
        manifest = tmp_path / "Ancientfish Idle.gif.json"
        manifest.write_text(json.dumps({"name": "Ancientfish Idle.gif", "file": "Ancientfish Idle.gif",
                                        "source": "cut", "text": "t"}), encoding="utf-8")
        candidate, _ = wiki_files._generated(manifest)
        held = files.Embargo("Companions", False, ("Ancientfish*",))
        [judged] = files.plan(_wiki(), [candidate], [held], set())
        assert judged.action is files.Action.EMBARGOED

    def test_a_lifted_embargo_holds_nothing_back(self, export: files.ImageIndex) -> None:
        lifted = files.Embargo("Companions", True, ("w7b*",))
        [judged] = files.plan(_wiki(), [export.named("Caviar.png")], [lifted], set())
        assert judged.action is files.Action.NEW

    def test_an_embargo_page_with_no_entry_stops_the_run(self) -> None:
        # A new embargo is read by a person before anything is uploaded again.
        wiki = _wiki(embargo_pages=["IdleOn:Embargoes/Companions", "IdleOn:Embargoes/New"])
        known = [files.Embargo("IdleOn:Embargoes/Companions", False, ("w7b*",))]
        with pytest.raises(files.EmbargoUnaccounted, match="Embargoes/New"):
            files.check_embargo_pages(wiki, known)

    def test_every_live_embargo_page_has_an_entry_today(self) -> None:
        # The five subpages listed on the wiki on 2026-09-28.
        live = [
            "IdleOn:Embargoes/Emperor",
            "IdleOn:Embargoes/Orion the Great Horned Owl's Feather Enterprise",
            "IdleOn:Embargoes/Poppy the Kangaroo Mouse's Fish Pond",
            "IdleOn:Embargoes/Wind Walker",
        ]
        assert files.check_embargo_pages(_wiki(embargo_pages=live), files.embargoes()) == live


def test_red_links_are_the_linked_files_the_wiki_lacks(export: files.ImageIndex) -> None:
    wiki = _wiki(
        files_held={"Caviar.png": "0" * 40},
        links={"Sailing": ["File:Caviar.png", "File:SailProg3.png"]},
    )
    assert files.red_file_links(wiki, ["Sailing"]) == ["SailProg3.png"]


class TestNamesAndFormats:
    def _candidates(self, tmp_path: Path) -> list[files.Candidate]:
        png = tmp_path / "a.png"
        png.write_bytes(b"\x89PNG data")
        return [
            files.Candidate("Evermine Nametag.png", png, "assets/data/EquipmentNametagReplica45.png"),
            files.Candidate("Evermine Nametag.png", png, "assets/data/EquipmentNametag45.png"),
            files.Candidate("Ore Muncher Idle.gif", png, "assets/graphics/1x/sprite-2-269.png"),
        ]

    def test_one_name_goes_to_one_asset_and_the_other_is_reported(self, tmp_path: Path) -> None:
        planned = files.plan(_wiki(), self._candidates(tmp_path), [], set())
        assert [one.action for one in planned[:2]] == [files.Action.TWICE, files.Action.NEW]
        assert "EquipmentNametag45.png" in planned[0].detail

    def test_a_png_is_never_sent_under_a_gif_name(self, tmp_path: Path) -> None:
        planned = files.plan(_wiki(), self._candidates(tmp_path), [], set())
        assert planned[2].action is files.Action.WRONG_FORMAT and "PNG" in planned[2].detail
