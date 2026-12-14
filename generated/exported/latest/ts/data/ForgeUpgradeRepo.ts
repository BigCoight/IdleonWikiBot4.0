import { ForgeUpgradeModel } from '../model/forgeUpgradeModel';
import { GameText } from '../model/gameText';

export class ForgeUpgradeBase { constructor(public index: number, public data: ForgeUpgradeModel) { } }



export const initForgeUpgradeRepo = () => {
    return [    
        new ForgeUpgradeBase(0, <ForgeUpgradeModel>{
            "index": 0,
            "maxLevel": 16,
            "name": new GameText("NEW_FORGE_SLOT"),
            "description": new GameText("OPENS_ANOTHER_SLOT_TO_SMELT_ORES_IN")
        }),
        new ForgeUpgradeBase(1, <ForgeUpgradeModel>{
            "index": 1,
            "maxLevel": 50,
            "name": new GameText("ORE_CAPACITY_BOOST"),
            "description": new GameText("INCREASES_MAX_ORES_PER_SLOT_BY_")
        }),
        new ForgeUpgradeBase(2, <ForgeUpgradeModel>{
            "index": 2,
            "maxLevel": 90,
            "name": new GameText("FORGE_SPEED"),
            "description": new GameText("ORES_ARE_TURNED_TO_BARS_+5%_FASTER")
        }),
        new ForgeUpgradeBase(3, <ForgeUpgradeModel>{
            "index": 3,
            "maxLevel": 85,
            "name": new GameText("FORGE_EXP_GAIN"),
            "description": new GameText("+1%_EXP_GAIN_FROM_ANVIL_PRODUCTION")
        }),
        new ForgeUpgradeBase(4, <ForgeUpgradeModel>{
            "index": 4,
            "maxLevel": 75,
            "name": new GameText("BAR_BONANZA"),
            "description": new GameText("+1%_CHANCE_TO_MAKE_AN_EXTRA_BAR")
        }),
        new ForgeUpgradeBase(5, <ForgeUpgradeModel>{
            "index": 5,
            "maxLevel": 60,
            "name": new GameText("PUFF_PUFF_GO"),
            "description": new GameText("+1%_FOR_A_CARD_DROP_WHEN_FORGING")
        })    
]
}
