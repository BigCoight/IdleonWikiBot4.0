"""What the behaviour catalogue is measured to name, and what it is not."""

from __future__ import annotations

from idleonwikibot.core.extract.behaviours import AttributeDef, Behaviour
from idleonwikibot.core.tools.reports.behaviours import Survey, render


def attribute(identifier: int, name: str) -> AttributeDef:
    return AttributeDef(
        id=identifier,
        full_name=name,
        name=f"_{name}",
        type="list",
        order=identifier,
        hidden=False,
        description="",
        dropdown="",
        default=None,
    )


def behaviour(name: str, names: list[str]) -> Behaviour:
    return Behaviour(
        id=1,
        name=name,
        classname=name,
        package="scripts",
        type="scene",
        actor_id=0,
        scene_id=0,
        description="",
        draw_order=0,
        design=True,
        attached_event=True,
        attributes=tuple(
            attribute(index, one) for index, one in enumerate(names, start=1)
        ),
        events=(),
        blocks=(),
    )


def survey(**rest: object) -> Survey:
    base: dict[str, object] = {
        "version": "x",
        "behaviours": [behaviour("SceneEvents_0", ["MonsterAlive", "Ycamera"])],
        "attributes": {"MonsterAlive": [0.0] * 56, "Holes": []},
        "containers": {"MonsterAlive", "Holes"},
        "top": {"MonsterAlive": 1, "Holes": 40},
    }
    base.update(rest)
    return Survey(**base)  # type: ignore[arg-type]


def test_a_setting_sharing_a_container_name_is_counted_and_not_promoted() -> None:
    # The whole negative result. The name is a behaviour's own setting, numbered
    # within that behaviour, so counting it as a name for a slot would put a
    # real word on an arbitrary index -- the failure decision 22 exists to stop.
    found = survey()
    assert found.shared == ["MonsterAlive"]
    assert "never states which slot" in render(found)


def test_a_container_the_attribute_list_does_not_declare_is_named() -> None:
    found = survey(containers={"MonsterAlive", "Holes", "Invented"})
    assert found.undeclared == ["Invented"]
    assert "`Invented`" in render(found)


def test_a_declared_length_the_bundle_indexes_past_is_reported_as_a_start() -> None:
    # A declared length reads exactly like the answer to how long a container
    # is. `MonsterRespawnTime` is declared 12 long and the bundle reaches slot
    # 468 of it, so treating one as an extent would cut 456 slots off it.
    found = survey(attributes={"MonsterAlive": [0.0] * 12}, top={"MonsterAlive": 468})
    assert found.overrun == [("MonsterAlive", 12, 468)]


def test_a_container_inside_its_declared_length_is_not_reported() -> None:
    found = survey(attributes={"MonsterAlive": [0.0] * 56}, top={"MonsterAlive": 1})
    assert found.overrun == []


def test_a_kind_of_thing_with_one_picture_is_not_asked_about() -> None:
    # The question is which of several pictures a thing shows. A kind with one
    # picture has no choice to make, so asking about it wastes the one thing
    # this document is short of: the reader's patience.
    from idleonwikibot.core.tools.reports.question_finders import ActorPicture
    from idleonwikibot.core.tools.reports.question_renderers import (
        actor_picture_question,
    )

    asked = actor_picture_question(
        [ActorPicture(kind="Scenery", instances=176, maps=1, pictures=56)]
    )
    assert "across 1 map," in "\n".join(asked)
    assert actor_picture_question([]) == []
