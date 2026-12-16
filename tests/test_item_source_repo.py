"""What a source says about where it came from, and how it was named.

Every route is driven with a stub of the repository it reads, so the assertions
are about `ItemSourceRepo` and not about the fifteen tables behind it. The one test
that needs a real build is the task shop's world alignment, which is a claim
about the game's own text and cannot be made against a stub.
"""

from __future__ import annotations

from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.cards.card_choices import CARD_CHOICES
from idleonwikibot.facts.general.random_events.random_event_loot import RANDOM_EVENT_LOOT
from idleonwikibot.facts.talents.away_candy_talent import AWAY_CANDY_TALENT
from idleonwikibot.facts.world_1.dungeons.keychains.flurbo_keychains import (
    FLURBO_KEYCHAINS,
)
from idleonwikibot.facts.world_2.alchemy.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.cards.card_choice import (
    CardArm,
    CardChain,
    CardChoicesRecord,
    TrapCards,
)
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.models.world_2.alchemy.alchemy_rules import (
    AlchemyShopReward,
    AlchemyShopStep,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import code_grant_names, worlds
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.items.item_source_code import _numbered
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo, _unique
from idleonwikibot.repos.world_2.arcade.arcade_buckets import ArcadeBucketRewardRepoRow


class _Version:
    """A build, as much of one as the naming routes touch: ``sections`` holds the numbered tables the handler
    route checks against; empty is a capture with no packed asset blob, where a written entry stands."""

    version = "1.00"
    def __init__(self, sections: dict[str, list[dict[str, Any]]] | None = None) -> None:
        self.sections = sections or {}
        self.problems: list[str] = []

    def has_section(self, name: str) -> bool:
        return name in self.sections

    def section(self, name: str) -> list[dict[str, Any]]:
        return self.sections[name]

    def problem(self, message: str) -> None:
        self.problems.append(message)

    def scene_names(self) -> dict[int, str]:
        return {int(row["id"]): str(row["name"]) for row in self.sections.get("_scenes", [])}


class _Rows:
    """A built repository, as much of one as a route here ever touches."""

    def __init__(self, rows: dict[str, Any]) -> None:
        self._rows = rows

    @property
    def as_list(self) -> list[Any]:
        return list(self._rows.values())

    def items(self) -> list[tuple[str, Any]]:
        return list(self._rows.items())

    def get(self, key: str) -> Any:
        return self._rows.get(key)


def _drop(item: str, kind: str = "Item", chance: float = 0.5, quantity: int = 1) -> Any:
    return SimpleNamespace(item=item, kind=kind, chance=chance, quantity=quantity, quest_link=None)


def _repo() -> ItemSourceRepo:
    """A `ItemSourceRepo` with every dependency stubbed and nothing built yet.

    Each stub holds one row, so a route that runs produces exactly one source
    and a route that stops running produces none.
    """
    repo = ItemSourceRepo.__new__(ItemSourceRepo)
    repo.version = _Version()  # type: ignore[assignment]
    repo.enemies = _Rows(  # type: ignore[assignment]
        {"mushG": SimpleNamespace(monster="mushG", drops=[_drop("Copper")])}
    )
    repo.tables = _Rows({"DropTable1": SimpleNamespace(drops=[_drop("Iron")])})  # type: ignore[assignment]
    repo.sub_tables = _Rows(  # type: ignore[assignment]
        {
            "DropTable1": SimpleNamespace(
                sources=[SimpleNamespace(name="mushG", chance=0.5, rolls=1, through="DropTable1")]
            )
        }
    )
    repo.recipes = _Rows(  # type: ignore[assignment]
        {"Bow": SimpleNamespace(internal_name="Bow", craft_number=1, tab=1)}
    )
    repo.anvil = _Rows({"Thread": SimpleNamespace(item="Thread")})  # type: ignore[assignment]
    repo.refinery = _Rows({"Refinery1": SimpleNamespace(name="Refinery1")})  # type: ignore[assignment]
    repo.fishing = _Rows(  # type: ignore[assignment]
        {
            "FishSmall": SimpleNamespace(
                fish="Fish1", pool="FishSmall", card_drop="CardsC8", card_chance=0.002
            )
        }
    )
    repo.vendors = _Rows(  # type: ignore[assignment]
        {
            "0": SimpleNamespace(
                map_index=0, stock=[SimpleNamespace(item="Grasslands1", quantity=3)]
            )
        }
    )
    repo.gems = _Rows(  # type: ignore[assignment]
        {
            "Quest90": SimpleNamespace(
                item="Quest90", shop_name="2 HOUR LANTERN", quantity=1, section="Caverns"
            )
        }
    )
    repo.flurbo = _Rows(  # type: ignore[assignment]
        {"Key0": SimpleNamespace(int_id="Key0", display_name="Mini Keychain")}
    )
    repo.skulls = _Rows(  # type: ignore[assignment]
        {"9": SimpleNamespace(rewards=[SimpleNamespace(item="Ladle", share=1)], quantity=3)}
    )
    repo.weekly = _Rows(  # type: ignore[assignment]
        {
            "Gold Food": SimpleNamespace(
                section="Items", internal_name="FoodG1", name="Gold Food"
            )
        }
    )
    repo.task_shop = _Rows({"0:0": SimpleNamespace(reward="TaskSa1", shop=0)})  # type: ignore[assignment]
    repo.quests = _Rows(  # type: ignore[assignment]
        {
            "Scripticus": SimpleNamespace(
                name="Scripticus",
                quests=[
                    SimpleNamespace(
                        name="Cans of Spinach",
                        internal_name="Scripticus1",
                        rewards=[
                            SimpleNamespace(
                                kind=ComponentKind.Item, item="Copper", quantity=5
                            )
                        ],
                    )
                ],
            )
        }
    )
    repo.post = _Rows(  # type: ignore[assignment]
        {
            "Alpine Suppliers": SimpleNamespace(
                name="Alpine Suppliers",
                rewards=[SimpleNamespace(item="CraftMat1", base=10)],
            )
        }
    )
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Bone0": SimpleNamespace(
                item="Bone0",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_1._event_KILL",
                        bundle="",
                        quantity=None,
                        runtime=True,
                    )
                ],
            )
        }
    )
    repo.monsters = _Rows({"mushG": SimpleNamespace(name="Green Mushroom")})  # type: ignore[assignment]
    repo.maps = _Rows({"GrasslandaTown": SimpleNamespace(id=0, name="Blunder Hills")})  # type: ignore[assignment]
    repo.timely = _Rows(  # type: ignore[assignment]
        {
            "EventBox:Quest49:Quest50": SimpleNamespace(
                item="Quest50",
                kind=SourceKind.EventBox,
                reference="Quest49",
                when=["Summer Break 2021"],
                chance=0.05,
                quantity=1,
                name="",
                available=False,
                runtime=False,
            )
        }
    )
    repo.uses = _Rows(  # type: ignore[assignment]
        {
            "Quest71:0": SimpleNamespace(
                used="Quest71", item="PremiumGem", quantity=1000, chance=0.0001, states=[]
            )
        }
    )
    repo.random_events = _Rows(  # type: ignore[assignment]
        {"EquipmentHats78": SimpleNamespace(item="EquipmentHats78", boss="mushG", one_in=80)}
    )
    repo.names = SimpleNamespace(  # type: ignore[assignment]
        resolved=lambda _source, key: NAMES.get(key)
    )
    repo.cards = _Rows(  # type: ignore[assignment]
        {
            "CardPack1:CardsA0": SimpleNamespace(
                pack="CardPack1", item="CardsA0", chance=0.1, quantity=None
            )
        }
    )
    repo.liquid_rewards = _Rows(  # type: ignore[assignment]
        {"2": AlchemyShopReward(index=2, item="PureWater", quantity=1.0)}
    )
    repo.liquid_purchases = _Rows({"2:0": SimpleNamespace(item=2, name="DISTILLED WATER")})  # type: ignore[assignment]
    gift = SimpleNamespace(
        bands=[SimpleNamespace(items=["ExpBalloon1"], otherwise=None, bands=None)],
        also="Quest26",
    )
    # The code facts the repository reads itself.
    facts = {
        LEVEL_UP_GIFT: gift,
        FLURBO_KEYCHAINS: SimpleNamespace(tiers=[1]),
        AWAY_CANDY_TALENT: SimpleNamespace(talent=25, hours=29.8, items=["Timecandy1"]),
        CARD_CHOICES: CardChoicesRecord(trap=TrapCards(prefix="Critter", arms=[CardArm(kind="one", card="CardsX0")]),
                                        worship=CardChain(arms=[CardArm(kind="one", card="CardsX0")])),
        RANDOM_EVENT_LOOT: SimpleNamespace(
            drops=[SimpleNamespace(item="Pearl4", chance=0.06, quantity=1, world=1)],
            families=[SimpleNamespace(family="EquipmentStatues", high=18, per_world=6)],
        ),
    }
    repo.fact = facts.get  # type: ignore[method-assign, assignment]
    repo.bubbles = _Rows(  # type: ignore[assignment]
        {
            "Kazam Cauldron:3": SimpleNamespace(
                bonus_key="LevelUpACTIVE", cauldron="Kazam Cauldron", name="LEVEL UP GIFT"
            )
        }
    )
    repo.arcade_odds = _Rows(  # type: ignore[assignment]
        {"a10": SimpleNamespace(reward="a10", item=None, per_launch=0.005)}
    )
    repo.arcade_grants = _Rows(  # type: ignore[assignment]
        {"a10": SimpleNamespace(items=[SimpleNamespace(item="Timecandy1", qty=1)])}
    )
    copper: list[ArcadeBucketRewardRepoRow] = [ArcadeBucketRewardRepoRow(tier=1, reward="a10", chance=1)]
    repo.arcade_buckets = _Rows({"1": SimpleNamespace(tier=1, name="Copper", rewards=copper)})  # type: ignore[assignment]
    repo.crossover = _Rows(  # type: ignore[assignment]
        {
            "0": SimpleNamespace(
                tier=0,
                drops=[
                    SimpleNamespace(
                        item="PremiumGem", quantity=30, times=10, times_computed=None
                    )
                ],
            )
        }
    )
    repo.nodes = _Rows(  # type: ignore[assignment]
        {"Copper": SimpleNamespace(id="Copper", skill="MINING", name="Copper")}
    )
    repo.critters = _Rows(  # type: ignore[assignment]
        {"Critter1": SimpleNamespace(internal_name="Critter1", display_name="Froge")}
    )
    repo.ores = _Rows({"Copper": SimpleNamespace(item="Copper", bar="CopperBar")})  # type: ignore[assignment]
    repo.obols = _Rows(  # type: ignore[assignment]
        {"ObolBronze0": SimpleNamespace(item="ObolBronze0", tier=0, combine_chance=0.25)}
    )
    repo.rarities = _Rows(  # type: ignore[assignment]
        {
            "0": SimpleNamespace(index=0, name="Bronze"),
            "1": SimpleNamespace(index=1, name="Silver"),
        }
    )
    repo.keychains = _Rows(  # type: ignore[assignment]
        {"EquipmentKeychain0": SimpleNamespace(name="EquipmentKeychain0", tier=1)}
    )
    repo.totems = _Rows({"0": SimpleNamespace(index=0, map_index=0)})  # type: ignore[assignment]
    repo.box_drops = _Rows({"drop": SimpleNamespace(item="Quest109", tokens=[])})  # type: ignore[assignment]
    repo.dungeon_kills = _Rows(  # type: ignore[assignment]
        {"1": SimpleNamespace(dungeon=1, monsters=["frogP"], items=["DungeonA1"])}
    )
    repo.cards_held = _Rows({"X0": SimpleNamespace(monster="frogP")})  # type: ignore[assignment]
    repo.card_chances = SimpleNamespace(dungeon_chances={"CardsX0": 0.004})  # type: ignore[assignment]
    repo.gifts = _Rows(  # type: ignore[assignment]
        {"ResetFrag": SimpleNamespace(item="ResetFrag", chance=0.04, talent=25)}
    )
    repo.talents = _Rows({"25": SimpleNamespace(name="Its Your Birthday!")})  # type: ignore[assignment]
    repo.signs = _Rows(  # type: ignore[assignment]
        {"Gum Drop": SimpleNamespace(candy=[("Timecandy1", 80.0)], drop_item="Pearl4", drop_one_in=1000000)}
    )
    repo.parchments = SimpleNamespace(  # type: ignore[assignment]
        row=lambda: SimpleNamespace(monster="fm_rat", item="RGenh", chance=0.001, other_item="RGenhB",
                                    other_quantity=1)
    )
    repo.stacks = _Rows(  # type: ignore[assignment]
        {"GemP25:ObolHyper0": SimpleNamespace(stack="GemP25", item="ObolHyper0", chance=0.25)}
    )
    return repo


#: The display names the stubbed `DisplayNameRepo` answers. A route that checks
#: an item exists before sourcing it finds these and nothing else.
NAMES = {
    "ResetFrag": "Talent Point Reset Fragment",
    "Timecandy1": "1 HR Time Candy",
    "Quest49": "Summer Cooler",
    "Quest71": "Gem Envelope",
    "CardPack1": "Newbie Card Pack",
    "Copper": "Copper Ore",
    "Critter1": "Froge",
    "Critter1A": "Golden Froge",
    "ObolBronze0": "Bronze STR Obol",
    "ObolSilver0": "Silver STR Obol",
    "GemP25": "Hyper Obol Stack",
    "Pearl4": "Black Pearl",
    "PremiumGem": "Gem",
    "EquipmentStatues13": "Beholder Statue",
}


class _DefaultDict(dict[str, list[ItemSource]]):
    """`defaultdict(list)` without importing it into every test."""

    def __missing__(self, key: str) -> list[ItemSource]:
        self[key] = []
        return self[key]


def _run(route: str) -> list[ItemSource]:
    """One route, against the stubs, flattened to the sources it wrote."""
    found = _DefaultDict()
    getattr(_repo(), route)(found)
    return [one for sources in found.values() for one in sources]


#: Every route, and the ``origin`` each one must stamp on what it writes. A
#: route added without an entry here is a route whose sources cannot be traced
#: back to it, which is the whole point of the field.
ROUTES = (
    ("_drops", "MonsterDropRepo"),
    ("_drop_tables", "DropTableRepo"),
    ("_recipes", "AnvilRecipeRepo"),
    ("_anvil", "AnvilProductionRepo"),
    ("_refinery", "RefineryCostRepo"),
    ("_fishing", "FishingPoolRepo"),
    ("_weekly_shop", "WeeklyBossShopRepo"),
    ("_task_shop", "TaskShopUpgradeRepo"),
    ("_quests", "NpcRepo"),
    ("_post_office", "PostOfficeOrderRepo"),
    ("_code", "ItemCodeGrantRepo"),
    ("_timely", "TimelySourceRepo"),
    ("_item_uses", "ItemUseOutcomeRepo"),
    ("_random_events", "RandomEventRewardRepo"),
    ("_card_packs", "CardPackCardRepo"),
    ("_level_up_gift", "AlchemyLevelUpGiftFacts"),
    ("_arcade", "ArcadeOddsRepo"),
    ("_crossover", "CrossoverRewardFacts"),
    ("_harvests", "SkillingNodeRepo"),
    ("_trapping", "TrappingCritterRepo"),
    ("_forge", "ForgeOreRepo"),
    ("_obol_combining", "ObolRuleRepo"),
    ("_liquid_shop", "AlchemyShopRewardFacts"),
    ("_obol_stacks", "ObolStackRepo"),
    ("_random_event_loot", "random_event_loot"),
    ("_worship", "WorshipTotemRepo"),
    ("_card_choices", "card_choices"),
    ("_away_candy", "away_candy_talent"),
    ("_star_sign_drops", "StarSignRepo"),
    ("_loot_dice", "DungeonKeychainBonusRepo"),
    ("_event_box_drops", "EventBoxDropRepo"),
    ("_dungeon_kills", "DungeonKillFacts"),
    ("_parchments", "RoyalParchmentDropsFacts"),
    ("_birthday_gift", "BirthdayGiftDropFacts"),
)


@pytest.mark.parametrize(("route", "origin"), ROUTES)
def test_a_route_stamps_its_own_origin_on_every_source(route: str, origin: str) -> None:
    # A wrong source is argued about unless it can be traced to what wrote it.
    # Dropping `origin` from one route would leave its rows anonymous while
    # every other route still looked correct.
    written = _run(route)
    assert written, f"{route} wrote nothing, so the test asserts nothing"
    assert {one.origin for one in written} == {origin}


def test_the_shops_route_stamps_a_different_origin_per_shop() -> None:
    # Four shops share one method. An origin taken from the method rather than
    # from the row would file a gem shop purchase under `VendorRepo`.
    written = _run("_shops")
    assert {one.origin for one in written} == {
        "VendorRepo",
        "GemShopItemRepo",
        "DungeonFlurboShopRepo",
        "KillroySkullShopRepo",
    }


def test_every_route_build_runs_is_checked_above() -> None:
    # The guard for a route added later. `build` is the only place that knows
    # the whole list, so the list is read off it rather than restated: a
    # fourteenth route would otherwise ship with nothing asserting it stamps an
    # origin at all.
    called = {
        name
        for name in ItemSourceRepo.build.__code__.co_names
        if name.startswith("_") and callable(getattr(ItemSourceRepo, name, None))
    }
    assert called == {name for name, _ in ROUTES} | {"_shops"}


def test_a_timely_source_is_named_after_its_box_and_says_when_it_ran() -> None:
    [one] = _run("_timely")
    assert (one.kind, one.name, one.named_by) == (
        SourceKind.EventBox,
        "Summer Cooler",
        SourceNamedBy.Item,
    )
    assert (one.when, one.available, one.chance) == (["Summer Break 2021"], False, 0.05)


def test_a_named_route_replaces_the_code_grant_from_the_same_behaviour() -> None:
    # The box's own branch hands the item over in the inventory's behaviour; that
    # grant is the box's, unnamed, and goes. A grant elsewhere stays.
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Quest50": SimpleNamespace(
                item="Quest50",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_38._customEvent_OpenEventBox",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    ),
                    SimpleNamespace(
                        reference="scripts.ActorEvents_1._event_KILL",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    ),
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._timely(found)
    repo._code(found)
    assert [str(one.kind) for one in found["Quest50"]] == ["EventBox", "Code"]


def test_a_monster_the_game_defines_is_named_from_its_own_table() -> None:
    written = _run("_drops")
    assert written[0].name == "Green Mushroom"
    assert written[0].named_by is SourceNamedBy.Monster


def test_a_drop_table_with_no_monster_behind_it_keeps_its_row_and_admits_the_gap() -> None:
    # `GrasslandsBoss` and `Boss6` are drop lists the game defines no monster
    # for, and their items really do drop. Deleting the row loses a source;
    # naming it after the boss whose list it resembles invents one, because the
    # chances differ. It stays, unnamed, and is counted.
    repo = _repo()
    repo.enemies = _Rows(  # type: ignore[assignment]
        {"Boss6": SimpleNamespace(monster="Boss6", drops=[_drop("EmpPart")])}
    )
    found = _DefaultDict()
    repo._drops(found)
    written = found["EmpPart"]
    assert [one.reference for one in written] == ["Boss6"]
    assert written[0].name == ""
    assert written[0].named_by is SourceNamedBy.Unnamed


def test_a_code_source_carries_no_engine_symbol() -> None:
    # `scripts.ActorEvents_1._event_KILL` is where the compiler put the call,
    # not where a player gets a Femur. `ItemCodeGrantRepo` keeps the handler against
    # the same item, so blanking it here loses nothing that can be looked up.
    written = _run("_code")
    assert written[0].reference == ""
    assert written[0].kind is SourceKind.Code


def test_a_handler_somebody_has_read_is_named_in_a_players_words() -> None:
    # The point of the override. `scripts.ActorEvents_1._event_KILL` sits on the
    # actor type the game calls `Monster` and fires on `KILL`, so a person wrote
    # down what it is. The symbol still never reaches the source.
    written = _run("_code")[0]
    assert written.name == "Killing a monster"
    assert written.named_by is SourceNamedBy.Handler
    assert written.render() == "Code: Killing a monster"
    assert "scripts." not in written.reference


def test_a_handler_nobody_has_read_is_an_admitted_gap() -> None:
    # Not `Kind`. A recipe never needed a name; an unread handler is a name
    # nobody has worked out yet, and a count that merges the two says nothing.
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Cash": SimpleNamespace(
                item="Cash",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_498.init",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._code(found)
    written = found["Cash"][0]
    assert written.name == ""
    assert written.named_by is SourceNamedBy.Unnamed
    assert written.render() == "Code"


def test_an_entry_whose_evidence_moved_is_dropped_and_reported() -> None:
    # The number in the handler is the identity and the actor name is the
    # evidence. If the game renumbers, an entry written against the old numbering
    # names something else -- so it is refused and said out loud, rather than
    # quietly putting "Killing a monster" on whatever now sits at that id.
    repo = _repo()
    version = _Version({"_resources": [{"id": 1, "kind": 1, "name": "SomethingElse"}]})
    repo.version = version  # type: ignore[assignment]
    found = _DefaultDict()
    repo._code(found)
    written = found["Bone0"][0]
    assert written.name == ""
    assert written.named_by is SourceNamedBy.Unnamed
    assert any("ActorEvents_1._event_KILL" in one for one in version.problems)


def test_a_scene_handler_is_named_by_the_map_it_runs_in() -> None:
    # `scripts.SceneEvents_<n>` numbers a map, and the game's own scene and map
    # tables spell that out. No entry in the override is needed or wanted.
    repo = _repo()
    repo.version = _Version(  # type: ignore[assignment]
        {"_scenes": [{"id": 27, "name": "ForestB"}]}
    )
    repo.maps = _Rows({"ForestB": SimpleNamespace(id=27, name="Shifty Sandbox")})  # type: ignore[assignment]
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Key1": SimpleNamespace(
                item="Key1",
                grants=[
                    SimpleNamespace(
                        reference="scripts.SceneEvents_27._event_KeyDrop",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._code(found)
    written = found["Key1"][0]
    assert written.name == "Shifty Sandbox"
    assert written.named_by is SourceNamedBy.Scene


@pytest.mark.parametrize(
    ("handler", "expected"),
    [
        ("scripts.ActorEvents_124._customBlock_dungeonKill", 124),
        ("scripts.SceneEvents_27._event_KeyDrop", 27),
        ("scripts.Design_23_23_EveryScene.init", None),
        ("scripts.ActorEvents_x._event_1", None),
    ],
)
def test_the_number_in_a_handler_is_read_off_its_prefix(
    handler: str, expected: int | None
) -> None:
    assert _numbered(handler) == expected


def test_every_named_handler_still_says_what_the_game_says_it_is(
    cut: Callable[..., Version]
) -> None:
    # The evidence check, run against a real build rather than a stub. An entry
    # here names a number, and the name beside it is what Stencyl's table called
    # that number when a person wrote the entry down. If the game ever renumbers,
    # this is what says so before a wrong name reaches a page.
    version = cut()
    actors = {
        int(str(row["id"])): str(row.get("name") or "")
        for row in version.section_records("_resources")
    }
    scenes = {
        int(str(row["id"])): str(row.get("name") or "")
        for row in version.section_records("_scenes")
    }
    for one in code_grant_names().values():
        table = scenes if one.handler.startswith("scripts.SceneEvents_") else actors
        number = _numbered(one.handler)
        assert number is not None, one.handler
        assert table.get(number) == one.actor, one.handler


def test_every_named_handler_is_one_the_game_still_compiles(
    cut: Callable[..., Version]
) -> None:
    # An entry for a handler nothing grants from is dead weight that reads as
    # coverage. The file is a classification of what `ItemCodeGrantRepo` found, so
    # every entry has to still be found.
    version = cut()
    grants = Loader.for_version(version).get(ItemCodeGrantRepo)
    seen = {
        str(grant.reference) for entry in grants.as_list for grant in entry.grants
    }
    for handler in code_grant_names():
        assert handler in seen, handler


def test_a_bundle_keeps_the_id_the_game_gave_it() -> None:
    # A bundle id is the game's own name for a thing it sells, unlike a handler.
    # Nothing spells `bun_r` out, so it is kept and admitted rather than dropped.
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "InvBag7": SimpleNamespace(
                item="InvBag7",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_12._customBlock_ArbitraryCode",
                        bundle="bun_r",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._code(found)
    written = found["InvBag7"][0]
    assert written.kind is SourceKind.Bundle
    assert written.reference == "bun_r"
    assert written.named_by is SourceNamedBy.Unnamed


def test_a_recipe_references_its_place_on_the_anvil_not_the_item_it_makes() -> None:
    # A reader is already on the item's page. "Recipe: Bow" on the Bow page says
    # the name back at them; the recipe's tab and position say where to find it.
    written = _run("_recipes")
    assert written[0].reference == "1:1"
    assert written[0].quantity is None
    assert written[0].named_by is SourceNamedBy.Kind
    assert written[0].render() == "Recipe: 1:1"


def test_a_vendor_is_named_by_the_map_it_stands_on() -> None:
    written = _run("_shops")
    vendor = next(one for one in written if one.origin == "VendorRepo")
    assert vendor.reference == "0"
    assert vendor.name == "Blunder Hills"
    assert vendor.named_by is SourceNamedBy.Map


def test_a_task_shop_is_referenced_by_position_and_named_by_its_world() -> None:
    # The description line is bonus text with the game's markers in it, and two
    # shops can write the same sentence. It cannot be an identifier.
    written = _run("_task_shop")
    assert written[0].reference == "0"
    assert written[0].name == worlds()[0]
    assert written[0].named_by is SourceNamedBy.World


def test_no_route_derives_a_page() -> None:
    # Deriving a page means asserting a monster's display name is also its wiki
    # title. It is, until the wiki writes a skilling node as a section link or
    # moves a page, and then the export publishes broken links that read as
    # answers. Only a person may say a source is one page.
    derived = [one for route, _ in ROUTES for one in _run(route)]
    assert derived, "no derived routes ran"
    assert {one.page for one in derived} == {""}


def test_identical_sources_on_one_item_collapse_to_one() -> None:
    # The game's own tables list the same row twice -- a shared table naming a
    # monster twice, a handler granting an item at several points -- and the
    # join reproduces every copy. The second copy says nothing the first did not.
    twice = [
        ItemSource(kind=SourceKind.Drop, reference="mushG", origin="MonsterDropRepo"),
        ItemSource(kind=SourceKind.Drop, reference="mushG", origin="MonsterDropRepo"),
    ]
    assert len(_unique(twice)) == 1


def test_two_rates_for_one_monster_are_two_sources() -> None:
    # One monster reaches one item through two shared tables at two rates. The
    # reference cannot tell them apart, so collapsing on it would lose a roll
    # the game really makes.
    rates = [
        ItemSource(
            kind=SourceKind.Drop,
            reference="Crystal2",
            origin="DropTableRepo",
            chance=0.02,
        ),
        ItemSource(
            kind=SourceKind.Drop,
            reference="Crystal2",
            origin="DropTableRepo",
            chance=0.03,
        ),
    ]
    assert len(_unique(rates)) == 2


def test_unique_keeps_the_order_the_routes_ran_in() -> None:
    ordered = [
        ItemSource(kind=SourceKind.Drop, reference="a", origin="MonsterDropRepo"),
        ItemSource(kind=SourceKind.Recipe, origin="AnvilRecipeRepo"),
        ItemSource(kind=SourceKind.Drop, reference="a", origin="MonsterDropRepo"),
    ]
    assert [one.kind for one in _unique(ordered)] == [
        SourceKind.Drop,
        SourceKind.Recipe,
    ]


def test_task_shops_are_laid_out_in_world_order(
    cut: Callable[..., Version]
) -> None:
    # The shop index is read as a world index. The game states the alignment in
    # its own text -- one line of every shop reads "All <world> Mobs respawn" --
    # and a shop inserted mid-section would rename every later one silently.
    # Checked against the game rather than assumed, because that is the only
    # evidence there is.
    # Built through the loader, which hands the repository the recipes it reads.
    shops = Source.for_version(cut()).repo(TaskShopUpgradeRepo)
    lines: dict[int, str] = {}
    for row in shops.as_list:
        text = f"{row.description_1} {row.description_2}"
        if "respawn" in text:
            lines[int(row.shop)] = text
    assert lines, "no shop states a world"
    for shop, text in lines.items():
        world = worlds()[shop]
        # The game drops the apostrophe from "Smolderin'" in this table and
        # keeps it in the map names, so the comparison is on the letters.
        spelled = world.replace("'", "").replace("-", "")
        assert spelled.lower() in text.replace("'", "").replace("-", "").lower(), (
            f"shop {shop} does not name {world}: {text}"
        )


def test_a_flurbo_keychain_row_sells_its_tier_not_the_key_its_id_spells() -> None:
    # Row 0's id is `Key0` and rows 1 to 3 spell dungeon keys (`Key1` is the
    # Forest Villa Key). Reading the id as the item would tell a reader the
    # Flurbo Shop sells dungeon keys; the row draws a keychain of its tier.
    found = _DefaultDict()
    _repo()._shops(found)
    assert "Key0" not in found
    [one] = found["EquipmentKeychain0"]
    assert (one.kind, one.reference, one.chance) == (SourceKind.FlurboShop, "Key0", 1.0)


def test_a_combined_obol_is_the_next_rarity_at_the_odds_of_one_try() -> None:
    [one] = _run("_obol_combining")
    found = _DefaultDict()
    _repo()._obol_combining(found)
    assert list(found) == ["ObolSilver0"]
    assert (one.reference, one.name, one.chance) == ("ObolBronze0", "Bronze STR Obol", 0.25)


def test_a_trap_gives_its_critter_and_the_critters_shiny() -> None:
    found = _DefaultDict()
    _repo()._trapping(found)
    assert sorted(found) == ["Critter1", "Critter1A"]
    assert {one.name for sources in found.values() for one in sources} == {"Froge"}


def test_a_node_whose_id_names_no_item_yields_nothing() -> None:
    # A Spelunking node's id (`Spelunking0`) is no item; sourcing it would add
    # an item nobody can find.
    repo = _repo()
    repo.nodes = _Rows(  # type: ignore[assignment]
        {
            "Copper": SimpleNamespace(id="Copper", skill="MINING", name="Copper"),
            "Spelunking0": SimpleNamespace(
                id="Spelunking0", skill="SPELUNKING", name="Fearful Tunnel"
            ),
            "Bug99": SimpleNamespace(id="Bug99", skill="CATCHING", name="Nothing"),
        }
    )
    found = _DefaultDict()
    repo._harvests(found)
    assert [(item, [one.kind for one in sources]) for item, sources in found.items()] == [
        ("Copper", [SourceKind.Mining])
    ]


def test_a_random_liquid_shop_purchase_gives_each_item_at_its_share_of_the_roll() -> None:
    repo = _repo()
    repo.liquid_rewards = _Rows(  # type: ignore[assignment]
        {
            "0": AlchemyShopReward(
                index=0,
                steps=[
                    AlchemyShopStep(below=0.25, items=["ObolBronze0"]),
                    AlchemyShopStep(below=None, items=["ObolBronze1", "ObolBronze2"]),
                ],
            )
        }
    )
    repo.liquid_purchases = _Rows({"0:0": SimpleNamespace(item=0, name="MEDIOCRE OBOLS")})  # type: ignore[assignment]
    found = _DefaultDict()
    repo._liquid_shop(found)
    assert {item: sources[0].chance for item, sources in found.items()} == {
        "ObolBronze0": 0.25,
        "ObolBronze1": 0.375,
        "ObolBronze2": 0.375,
    }
    assert {sources[0].name for sources in found.values()} == {"MEDIOCRE OBOLS"}


def test_the_level_up_gift_is_named_by_its_bubble_and_states_no_chance() -> None:
    # A band behind a condition hands its range to the next band when the
    # condition fails, so no band has one fixed chance; stating one would be
    # a rate the game does not have.
    written = _run("_level_up_gift")
    assert {one.name for one in written} == {"LEVEL UP GIFT"}
    assert {one.reference for one in written} == {"Kazam Cauldron"}
    assert {one.chance for one in written} == {None}
    found = _DefaultDict()
    _repo()._level_up_gift(found)
    assert sorted(found) == ["ExpBalloon1", "Quest26"]


def test_an_arcade_reward_of_one_item_is_that_item_at_its_odds_per_ball() -> None:
    [one] = _run("_arcade")
    assert (one.kind, one.chance, one.quantity) == (SourceKind.Arcade, 0.005, 1.0)
    # Named after its bucket, which the wiki names and the game does not.
    assert (one.name, one.named_by) == ("Copper", SourceNamedBy.Written)


def test_a_crossover_drop_in_a_loop_gives_the_loops_count_times_its_quantity() -> None:
    [one] = _run("_crossover")
    assert (one.reference, one.quantity) == ("0", 300.0)


def test_a_random_event_drop_from_a_later_world_says_so_and_a_statue_states_no_chance() -> None:
    found = _DefaultDict()
    _repo()._random_event_loot(found)
    [pearl] = found["Pearl4"]
    [statue] = found["EquipmentStatues13"]
    assert (pearl.kind, pearl.chance, pearl.condition) == (SourceKind.RandomEvent, 0.06, "")
    assert (statue.chance, statue.condition) == (None, "World 3+")


def test_an_obol_stack_is_an_item_used() -> None:
    [one] = _run("_obol_stacks")
    assert (one.kind, one.name, one.chance) == (SourceKind.ItemUse, "Hyper Obol Stack", 0.25)


def test_a_grant_from_a_place_is_published_as_that_place() -> None:
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Dung3Ice": SimpleNamespace(
                item="Dung3Ice",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_124._customBlock_dungeonKill",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._code(found)
    [one] = found["Dung3Ice"]
    assert (one.kind, one.name, one.named_by) == (SourceKind.Dungeon, "", SourceNamedBy.Kind)


def test_a_place_grant_gives_way_to_the_places_own_route() -> None:
    # The Liquid Shop route reads the same purchase branch the alchemy shop's
    # grant is compiled into; publishing both would list one purchase twice.
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "PureWater": SimpleNamespace(
                item="PureWater",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_232._customEvent_AlchShopPurchase",
                        bundle="",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._liquid_shop(found)
    repo._code(found)
    assert [one.kind for one in found["PureWater"]] == [SourceKind.LiquidShop]


def test_a_critters_own_drop_list_becomes_the_traps_and_is_not_repeated() -> None:
    # Each critter is also a monster of its name whose drops are the critter
    # at 100% and its card. Read as a drop and again as the trap, the critter
    # would be listed twice; the card would say it drops from a monster.
    repo = _repo()
    found = _DefaultDict()
    for item, chance in (("Critter1", 1.0), ("CardsC11", 0.00022)):
        found[item].append(
            ItemSource(
                kind=SourceKind.Drop, reference="CritterCard1", name="Froge",
                named_by=SourceNamedBy.Monster, origin="MonsterDropRepo", chance=chance,
            )
        )
    repo._trapping(found)
    assert [(one.kind, one.chance) for one in found["Critter1"]] == [(SourceKind.Trapping, 1.0)]
    assert [one.kind for one in found["CardsC11"]] == [SourceKind.Trapping]
    assert [one.origin for one in found["Critter1A"]] == ["TrappingCritterRepo"]


def test_the_shops_limited_specials_tab_gives_way_to_the_limited_specials_route() -> None:
    repo = _repo()
    repo.gems = _Rows(  # type: ignore[assignment]
        {
            "EquipmentKeychain11": SimpleNamespace(
                item="EquipmentKeychain11", shop_name="DROP RATE KEYCHAIN",
                quantity=1, section="Limited Specials",
            )
        }
    )
    found = _DefaultDict()
    found["EquipmentKeychain11"].append(
        ItemSource(kind=SourceKind.LimitedSpecial, origin="TimelySourceRepo")
    )
    repo._shops(found)
    assert [one.kind for one in found["EquipmentKeychain11"]] == [SourceKind.LimitedSpecial]


def test_an_item_the_shop_always_sells_is_not_a_limited_special() -> None:
    # A list marks an item with a Limited Specials row as time-limited; one the
    # shop sells every day is not, whatever period also offered it.
    repo = _repo()
    found = _DefaultDict()
    found["Quest90"].append(ItemSource(kind=SourceKind.LimitedSpecial, origin="TimelySourceRepo"))
    repo._shops(found)
    assert [one.kind for one in found["Quest90"]] == [SourceKind.GemShop]


def test_a_totem_battle_rewards_the_soul_after_its_index_named_by_its_map() -> None:
    repo = _repo()
    repo.totems = _Rows({"0": SimpleNamespace(index=0, map_index=0)})  # type: ignore[assignment]
    found = _DefaultDict()
    repo._worship(found)
    [one] = found["Soul1"]
    assert (one.kind, one.name, one.origin) == (SourceKind.Worship, "Blunder Hills", "WorshipTotemRepo")


def test_a_souls_own_drop_list_becomes_the_battles_named_by_the_totems_map() -> None:
    repo = _repo()
    repo.totems = _Rows({"0": SimpleNamespace(index=0, map_index=0)})  # type: ignore[assignment]
    repo.names = SimpleNamespace(  # type: ignore[assignment]
        resolved=lambda _source, key: {"Soul1": "Forest Soul"}.get(key)
    )
    found = _DefaultDict()
    found["Soul1"].append(
        ItemSource(
            kind=SourceKind.Drop, reference="SoulCard1", name="Forest Soul",
            named_by=SourceNamedBy.Monster, origin="MonsterDropRepo", chance=1.0,
        )
    )
    repo._worship(found)
    assert [(one.kind, one.name, one.chance) for one in found["Soul1"]] == [
        (SourceKind.Worship, "Blunder Hills", 1.0)
    ]


def test_the_running_events_box_and_tokens_drop_from_any_monster() -> None:
    repo = _repo()
    repo.box_drops = _Rows(  # type: ignore[assignment]
        {"drop": SimpleNamespace(item="Quest109", tokens=[SimpleNamespace(item="Quest111")])}
    )
    found = _DefaultDict()
    repo._event_box_drops(found)
    assert sorted(found) == ["Quest109", "Quest111"]
    assert {one.kind for sources in found.values() for one in sources} == {SourceKind.EventDrop}


def test_a_star_sign_gives_its_candy_with_no_chance_and_its_kill_drop_at_one_in_its_count() -> None:
    found = _DefaultDict()
    _repo()._star_sign_drops(found)
    [candy] = found["Timecandy1"]
    [kill] = found["Pearl4"]
    assert (candy.kind, candy.name, candy.chance) == (SourceKind.StarSign, "Gum Drop", None)
    assert kill.chance == 1e-6
