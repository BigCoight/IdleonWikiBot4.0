import { SpawnStepModel } from '../model/spawnStepModel';
import { WorldBossEntryModel } from '../model/worldBossEntryModel';

export class WorldBossEntryBase { constructor(public index: number, public data: WorldBossEntryModel) { } }



export const initWorldBossRepo = () => {
    return [    
        new WorldBossEntryBase(0, <WorldBossEntryModel>{
            "id": "mini4a",
            "cap": 8,
            "schedule": [
                {
                    "spawns": 1,
                    "days": 4
                },
                {
                    "spawns": 2,
                    "days": 7
                },
                {
                    "spawns": 3,
                    "days": 12
                },
                {
                    "spawns": 4,
                    "days": 19
                },
                {
                    "spawns": 5,
                    "days": 28
                },
                {
                    "spawns": 6,
                    "days": 39
                },
                {
                    "spawns": 7,
                    "days": 52
                },
                {
                    "spawns": 8,
                    "days": 67
                }
            ]
        }),
        new WorldBossEntryBase(1, <WorldBossEntryModel>{
            "id": "mini3a",
            "cap": 10,
            "schedule": [
                {
                    "spawns": 1,
                    "days": 4
                },
                {
                    "spawns": 2,
                    "days": 7
                },
                {
                    "spawns": 3,
                    "days": 11
                },
                {
                    "spawns": 4,
                    "days": 16
                },
                {
                    "spawns": 5,
                    "days": 22
                },
                {
                    "spawns": 6,
                    "days": 29
                },
                {
                    "spawns": 7,
                    "days": 38
                },
                {
                    "spawns": 8,
                    "days": 47
                },
                {
                    "spawns": 9,
                    "days": 58
                },
                {
                    "spawns": 10,
                    "days": 69
                }
            ]
        }),
        new WorldBossEntryBase(2, <WorldBossEntryModel>{
            "id": "mini6a",
            "cap": 6,
            "schedule": [
                {
                    "spawns": 1,
                    "days": 4
                },
                {
                    "spawns": 2,
                    "days": 7
                },
                {
                    "spawns": 3,
                    "days": 12
                },
                {
                    "spawns": 4,
                    "days": 19
                },
                {
                    "spawns": 5,
                    "days": 28
                },
                {
                    "spawns": 6,
                    "days": 39
                }
            ]
        }),
        new WorldBossEntryBase(3, <WorldBossEntryModel>{
            "id": "mini5a",
            "cap": 6,
            "schedule": [
                {
                    "spawns": 1,
                    "days": 4
                },
                {
                    "spawns": 2,
                    "days": 7
                },
                {
                    "spawns": 3,
                    "days": 12
                },
                {
                    "spawns": 4,
                    "days": 19
                },
                {
                    "spawns": 5,
                    "days": 28
                },
                {
                    "spawns": 6,
                    "days": 39
                }
            ]
        })    
]
}
