# The behaviour catalogue, and what it does not name

`behaviors.mbs` on **1.20d**. Written by `core.tools.reports.behaviours`; do not hand-edit.

## The answer first

**248 behaviour scripts, 5,029 settings between them, and 6 of those settings share a name with one of the 122 save containers the bundle indexes.**

None of the six is a name for anything. A behaviour's settings are numbered within that behaviour and start again at 1 for the next one, so a setting called `Divinity` is a script that reads the container, not a name for a slot of it. Nothing here enters the naming pipeline.

The file is 162 scene scripts, 63 actor scripts and 23 attached to neither.

## What it holds

| | |
| --- | ---: |
| scripts | 248 |
| settings | 5,029 |
| distinct setting names | 766 |
| events | 2,740 |
| blocks | 268 |

### The 12 scripts with the most settings

| Script | Attached to | Settings | Events |
| --- | --- | ---: | ---: |
| `ActorEvents_29` | actor 29 | 117 | 58 |
| `ActorEvents_20` | actor 20 | 49 | 22 |
| `ActorEvents_1` | actor 1 | 43 | 15 |
| `ActorEvents_38` | actor 38 | 43 | 28 |
| `EveryScene` | scene | 40 | 36 |
| `SceneEvents_112` | scene | 36 | 14 |
| `SceneEvents_136` | scene | 36 | 14 |
| `ActorEvents_116` | actor 116 | 35 | 43 |
| `SceneEvents_94` | scene | 35 | 13 |
| `SceneEvents_10` | scene | 34 | 26 |
| `SceneEvents_75` | scene | 34 | 10 |
| `SceneEvents_139` | scene | 34 | 11 |

## What it names, and what it does not

Of 766 distinct setting names, 20 are also one of the game's own attributes and **6 are a save container the bundle indexes**:

| Setting | Declared by |
| --- | --- |
| `Divinity` | `SceneEvents_142` |
| `DummyList` | `ActorEvents_1`, `ActorEvents_29`, `ActorEvents_38`, `EveryScene` |
| `DummyList2` | `ActorEvents_20`, `ActorEvents_29`, `EveryScene`, `ActorEvents_83` |
| `DummyList3` | `ActorEvents_20`, `ActorEvents_29`, `EveryScene`, `ActorEvents_116` |
| `MonsterAlive` | `SceneEvents_0`, `SceneEvents_1`, `SceneEvents_3`, `SceneEvents_4` |
| `SkillLevelsMAX` | `ActorEvents_29` |

Each of those is a setting **inside** the script beside it, numbered within that script. The file states which behaviour has a setting of that name; it never states which slot of the container anything is. That is the whole of the negative result, and it is the reason nothing in this file arrives as a proposal.

## What it is good for

A map attaches behaviours and lists the values their settings were given, keyed by those per-script ids -- so this catalogue is the only thing that can put a name to a value a map carries. `_maps.json` carries the values and `_behaviours.json` the names; the join is the script's id and then the setting's.

## `game.mbs`, which is a different file and a better one

The game's own attribute list declares **254 attributes**, and **all 122 of the 122 containers the bundle indexes are among them**. That is the container universe corroborated from outside the JavaScript, and it names nothing inside any of them.

**Its lengths are starting values, not extents**, which is worth writing down because a declared length looks exactly like the answer to how long a container is. Where the bundle indexes past one:

| Container | Declared length | Highest slot the bundle reaches |
| --- | ---: | ---: |
| `MTXpreSelect` | 3 | 3 |
| `MonsterRespawnTime` | 12 | 468 |
| `NodeLength` | 31 | 113 |
