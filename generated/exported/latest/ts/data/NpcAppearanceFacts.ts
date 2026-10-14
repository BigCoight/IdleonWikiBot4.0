import { NpcAppearanceModel } from '../model/npcAppearanceModel';

export class NpcAppearanceBase { constructor(public index: number, public data: NpcAppearanceModel) { } }



export const initNpcAppearanceFacts = () => {
    return [    
        new NpcAppearanceBase(0, <NpcAppearanceModel>{
            "npc": "Woodsman",
            "firstLevel": 11,
            "highestLevel": undefined,
            "classes": [],
            "talkLevel": undefined
        }),
        new NpcAppearanceBase(1, <NpcAppearanceModel>{
            "npc": "Nebulyte",
            "firstLevel": undefined,
            "highestLevel": undefined,
            "classes": [
                "Maestro",
                "Voidwalker",
                "Infinilyte"
            ],
            "talkLevel": 150
        }),
        new NpcAppearanceBase(2, <NpcAppearanceModel>{
            "npc": "Obol_Altar",
            "firstLevel": undefined,
            "highestLevel": 30,
            "classes": [],
            "talkLevel": undefined
        }),
        new NpcAppearanceBase(3, <NpcAppearanceModel>{
            "npc": "Postboy_Pablob",
            "firstLevel": undefined,
            "highestLevel": 50,
            "classes": [],
            "talkLevel": undefined
        })    
]
}
