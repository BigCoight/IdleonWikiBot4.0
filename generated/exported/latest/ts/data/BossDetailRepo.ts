import { BossAttackModel } from '../model/bossAttackModel';
import { BossDetailsModel } from '../model/bossDetailsModel';
import { GameText } from '../model/gameText';

export class BossDetailsBase { constructor(public index: number, public data: BossDetailsModel) { } }



export const initBossDetailRepo = () => {
    return [    
        new BossDetailsBase(0, <BossDetailsModel>{
            "internalName": "wolfA",
            "health": 60000,
            "defence": 5,
            "exp": 15000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 50,
                    "name": "Fireball"
                },
                {
                    "index": 1,
                    "damage": 70,
                    "name": "Stomp"
                },
                {
                    "index": 2,
                    "damage": 50,
                    "name": "Rock Spikes"
                },
                {
                    "index": 3,
                    "damage": 35,
                    "name": "Spike Traps"
                },
                {
                    "index": 4,
                    "damage": 100,
                    "name": "Sword Swing"
                },
                {
                    "index": 5,
                    "damage": 150,
                    "name": "Uppercut"
                },
                {
                    "index": 6,
                    "damage": 90,
                    "name": "Rocketfist"
                }
            ],
            "displayName": new GameText("Amarok")
        }),
        new BossDetailsBase(1, <BossDetailsModel>{
            "internalName": "wolfB",
            "health": 8000000,
            "defence": 1350,
            "exp": 400000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 650,
                    "name": "Fireball"
                },
                {
                    "index": 1,
                    "damage": 1500,
                    "name": "Stomp"
                },
                {
                    "index": 2,
                    "damage": 800,
                    "name": "Rock Spikes"
                },
                {
                    "index": 3,
                    "damage": 675,
                    "name": "Spike Traps"
                },
                {
                    "index": 4,
                    "damage": 1500,
                    "name": "Sword Swing"
                },
                {
                    "index": 5,
                    "damage": 3000,
                    "name": "Uppercut"
                },
                {
                    "index": 6,
                    "damage": 1000,
                    "name": "Rocketfist"
                }
            ],
            "displayName": new GameText("Chaotic_Amarok")
        }),
        new BossDetailsBase(2, <BossDetailsModel>{
            "internalName": "wolfC",
            "health": 100000000,
            "defence": 8000,
            "exp": 50000000,
            "keys": 30,
            "attacks": [
                {
                    "index": 0,
                    "damage": 3650,
                    "name": "Fireball"
                },
                {
                    "index": 1,
                    "damage": 5500,
                    "name": "Stomp"
                },
                {
                    "index": 2,
                    "damage": 3800,
                    "name": "Rock Spikes"
                },
                {
                    "index": 3,
                    "damage": 3675,
                    "name": "Spike Traps"
                },
                {
                    "index": 4,
                    "damage": 5500,
                    "name": "Sword Swing"
                },
                {
                    "index": 5,
                    "damage": 8000,
                    "name": "Uppercut"
                },
                {
                    "index": 6,
                    "damage": 5000,
                    "name": "Rocketfist"
                }
            ],
            "displayName": new GameText("Radiant_Amarok")
        }),
        new BossDetailsBase(3, <BossDetailsModel>{
            "internalName": "Boss2A",
            "health": 4000000,
            "defence": 150,
            "exp": 100000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1250,
                    "name": "Hammer"
                },
                {
                    "index": 1,
                    "damage": 300,
                    "name": "Scimitar"
                },
                {
                    "index": 2,
                    "damage": 350,
                    "name": "Fire Column"
                },
                {
                    "index": 3,
                    "damage": 450,
                    "name": "Purple Psionic Hoops"
                },
                {
                    "index": 4,
                    "damage": 5000,
                    "name": "Finger Gun"
                },
                {
                    "index": 5,
                    "damage": 10000,
                    "name": "Headpat"
                },
                {
                    "index": 6,
                    "damage": 400,
                    "name": "Blue Psionic Hoops"
                }
            ],
            "displayName": new GameText("Efaunt")
        }),
        new BossDetailsBase(4, <BossDetailsModel>{
            "internalName": "Boss2B",
            "health": 30000000,
            "defence": 3000,
            "exp": 2000000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1800,
                    "name": "Hammer"
                },
                {
                    "index": 1,
                    "damage": 4000,
                    "name": "Scimitar"
                },
                {
                    "index": 2,
                    "damage": 2000,
                    "name": "Fire Column"
                },
                {
                    "index": 3,
                    "damage": 1500,
                    "name": "Purple Psionic Hoops"
                },
                {
                    "index": 4,
                    "damage": 2500,
                    "name": "Finger Gun"
                },
                {
                    "index": 5,
                    "damage": 5000,
                    "name": "Headpat"
                },
                {
                    "index": 6,
                    "damage": 3300,
                    "name": "Blue Psionic Hoops"
                }
            ],
            "displayName": new GameText("Chaotic_Efaunt")
        }),
        new BossDetailsBase(5, <BossDetailsModel>{
            "internalName": "Boss2C",
            "health": 400000000,
            "defence": 15000,
            "exp": 100000000,
            "keys": 40,
            "attacks": [
                {
                    "index": 0,
                    "damage": 18000,
                    "name": "Hammer"
                },
                {
                    "index": 1,
                    "damage": 40000,
                    "name": "Scimitar"
                },
                {
                    "index": 2,
                    "damage": 20000,
                    "name": "Fire Column"
                },
                {
                    "index": 3,
                    "damage": 15000,
                    "name": "Purple Psionic Hoops"
                },
                {
                    "index": 4,
                    "damage": 25000,
                    "name": "Finger Gun"
                },
                {
                    "index": 5,
                    "damage": 50000,
                    "name": "Headpat"
                },
                {
                    "index": 6,
                    "damage": 33000,
                    "name": "Blue Psionic Hoops"
                }
            ],
            "displayName": new GameText("Gilded_Efaunt")
        }),
        new BossDetailsBase(6, <BossDetailsModel>{
            "internalName": "Boss3A",
            "health": 20000000,
            "defence": 1250,
            "exp": 750000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 3200,
                    "name": "Front Stomp"
                },
                {
                    "index": 1,
                    "damage": 3600,
                    "name": "Back Stomp"
                },
                {
                    "index": 2,
                    "damage": 2500,
                    "name": "Frozen Spikes"
                },
                {
                    "index": 3,
                    "damage": 2100,
                    "name": "Falling Icicles"
                },
                {
                    "index": 4,
                    "damage": 3500,
                    "name": "Tusk Swipe"
                }
            ],
            "displayName": new GameText("Chizoar")
        }),
        new BossDetailsBase(7, <BossDetailsModel>{
            "internalName": "Boss3B",
            "health": 250000000,
            "defence": 7500,
            "exp": 10000000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 6000,
                    "name": "Front Stomp"
                },
                {
                    "index": 1,
                    "damage": 9000,
                    "name": "Back Stomp"
                },
                {
                    "index": 2,
                    "damage": 5000,
                    "name": "Frozen Spikes"
                },
                {
                    "index": 3,
                    "damage": 4000,
                    "name": "Falling Icicles"
                },
                {
                    "index": 4,
                    "damage": 6000,
                    "name": "Tusk Swipe"
                }
            ],
            "displayName": new GameText("Chaotic_Chizoar")
        }),
        new BossDetailsBase(8, <BossDetailsModel>{
            "internalName": "Boss3C",
            "health": 2000000000,
            "defence": 25000,
            "exp": 500000000,
            "keys": 50,
            "attacks": [
                {
                    "index": 0,
                    "damage": 18000,
                    "name": "Front Stomp"
                },
                {
                    "index": 1,
                    "damage": 40000,
                    "name": "Back Stomp"
                },
                {
                    "index": 2,
                    "damage": 20000,
                    "name": "Frozen Spikes"
                },
                {
                    "index": 3,
                    "damage": 15000,
                    "name": "Falling Icicles"
                },
                {
                    "index": 4,
                    "damage": 25000,
                    "name": "Tusk Swipe"
                },
                {
                    "index": 5,
                    "damage": 50000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 33000,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Blighted_Chizoar")
        }),
        new BossDetailsBase(9, <BossDetailsModel>{
            "internalName": "Boss4A",
            "health": 80000000,
            "defence": 2500,
            "exp": 750000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1000,
                    "name": "Talk no Jutsu"
                },
                {
                    "index": 1,
                    "damage": 1500,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 800,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 450,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 5000,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 10000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 400,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Massive_Troll")
        }),
        new BossDetailsBase(10, <BossDetailsModel>{
            "internalName": "Boss4B",
            "health": 350000000,
            "defence": 5,
            "exp": 30000000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1800,
                    "name": "Talk no Jutsu"
                },
                {
                    "index": 1,
                    "damage": 4000,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 2000,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 1500,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 2500,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 5000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 3300,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Chaotic_Troll")
        }),
        new BossDetailsBase(11, <BossDetailsModel>{
            "internalName": "Boss4C",
            "health": 2000000000,
            "defence": 25,
            "exp": 1000000000,
            "keys": 60,
            "attacks": [
                {
                    "index": 0,
                    "damage": 18000,
                    "name": "Talk no Jutsu"
                },
                {
                    "index": 1,
                    "damage": 40000,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 20000,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 15000,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 25000,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 50000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 33000,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Blitzkrieg_Troll")
        }),
        new BossDetailsBase(12, <BossDetailsModel>{
            "internalName": "Boss5A",
            "health": 1000000000,
            "defence": 2500,
            "exp": 20000000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1000,
                    "name": undefined
                },
                {
                    "index": 1,
                    "damage": 1500,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 800,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 450,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 5000,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 10000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 400,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Kattlekruk")
        }),
        new BossDetailsBase(13, <BossDetailsModel>{
            "internalName": "Boss5B",
            "health": 1000000000,
            "defence": 5,
            "exp": 700000000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1800,
                    "name": undefined
                },
                {
                    "index": 1,
                    "damage": 4000,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 2000,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 1500,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 2500,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 5000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 3300,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Chaotic_Kattlekruk")
        }),
        new BossDetailsBase(14, <BossDetailsModel>{
            "internalName": "Boss5C",
            "health": 1000000000,
            "defence": 25,
            "exp": 2000000000,
            "keys": 70,
            "attacks": [
                {
                    "index": 0,
                    "damage": 18000,
                    "name": undefined
                },
                {
                    "index": 1,
                    "damage": 40000,
                    "name": undefined
                },
                {
                    "index": 2,
                    "damage": 20000,
                    "name": undefined
                },
                {
                    "index": 3,
                    "damage": 15000,
                    "name": undefined
                },
                {
                    "index": 4,
                    "damage": 25000,
                    "name": undefined
                },
                {
                    "index": 5,
                    "damage": 50000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 33000,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Sacrilegious_Kattlekruk")
        }),
        new BossDetailsBase(15, <BossDetailsModel>{
            "internalName": "Boss6A",
            "health": 1000000000,
            "defence": 2500,
            "exp": 20000000,
            "keys": 1,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1000,
                    "name": "Spinning Blades!"
                },
                {
                    "index": 1,
                    "damage": 1500,
                    "name": "Toxic Deluge!"
                },
                {
                    "index": 2,
                    "damage": 800,
                    "name": "Guards, sieze him!"
                },
                {
                    "index": 3,
                    "damage": 450,
                    "name": "Mudslide!"
                },
                {
                    "index": 4,
                    "damage": 5000,
                    "name": "Energy Surge!"
                },
                {
                    "index": 5,
                    "damage": 10000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 400,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Emperor")
        }),
        new BossDetailsBase(16, <BossDetailsModel>{
            "internalName": "Boss6B",
            "health": 1000000000,
            "defence": 5,
            "exp": 700000000,
            "keys": 5,
            "attacks": [
                {
                    "index": 0,
                    "damage": 1800,
                    "name": "Spinning Blades!"
                },
                {
                    "index": 1,
                    "damage": 4000,
                    "name": "Toxic Deluge!"
                },
                {
                    "index": 2,
                    "damage": 2000,
                    "name": "Guards, sieze him!"
                },
                {
                    "index": 3,
                    "damage": 1500,
                    "name": "Mudslide!"
                },
                {
                    "index": 4,
                    "damage": 2500,
                    "name": "Energy Surge!"
                },
                {
                    "index": 5,
                    "damage": 5000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 3300,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Chaotic_Emperor")
        }),
        new BossDetailsBase(17, <BossDetailsModel>{
            "internalName": "Boss6C",
            "health": 1000000000,
            "defence": 25,
            "exp": 2000000000,
            "keys": 70,
            "attacks": [
                {
                    "index": 0,
                    "damage": 18000,
                    "name": "Spinning Blades!"
                },
                {
                    "index": 1,
                    "damage": 40000,
                    "name": "Toxic Deluge!"
                },
                {
                    "index": 2,
                    "damage": 20000,
                    "name": "Guards, sieze him!"
                },
                {
                    "index": 3,
                    "damage": 15000,
                    "name": "Mudslide!"
                },
                {
                    "index": 4,
                    "damage": 25000,
                    "name": "Energy Surge!"
                },
                {
                    "index": 5,
                    "damage": 50000,
                    "name": undefined
                },
                {
                    "index": 6,
                    "damage": 33000,
                    "name": undefined
                }
            ],
            "displayName": new GameText("Sovereign_Emperor")
        })    
]
}
