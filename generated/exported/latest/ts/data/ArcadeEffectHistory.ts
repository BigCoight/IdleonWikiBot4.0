import { EarlierValueModel } from '../model/earlierValueModel';
import { GameText } from '../model/gameText';

export class EarlierValueBase { constructor(public index: number, public data: EarlierValueModel) { } }



export const initArcadeEffectHistory = () => {
    return [    
        new EarlierValueBase(0, <EarlierValueModel>{
            "key": "Bonus 32",
            "build": "1.00",
            "before": new GameText("+{% Arti Find"),
            "after": new GameText("+{% Artifact Find")
        }),
        new EarlierValueBase(1, <EarlierValueModel>{
            "key": "Bonus 30",
            "build": "1.05",
            "before": new GameText("+{% Breed Pet DMG"),
            "after": new GameText("+{% Breed Mob DMG")
        }),
        new EarlierValueBase(2, <EarlierValueModel>{
            "key": "Bonus 23",
            "build": "1.23",
            "before": new GameText("+{% Trapping Critters"),
            "after": new GameText("}x Trapping Critters")
        }),
        new EarlierValueBase(3, <EarlierValueModel>{
            "key": "Bonus 24",
            "build": "1.23",
            "before": new GameText("+{% Worship Souls"),
            "after": new GameText("}x Worship Souls")
        }),
        new EarlierValueBase(4, <EarlierValueModel>{
            "key": "Bonus 28",
            "build": "1.23",
            "before": new GameText("+{% Cook SPD multi"),
            "after": new GameText("}x Cooking Speed")
        }),
        new EarlierValueBase(5, <EarlierValueModel>{
            "key": "Bonus 38",
            "build": "1.23",
            "before": new GameText("+{% Villager XP multi"),
            "after": new GameText("}x Villager XP multi")
        }),
        new EarlierValueBase(6, <EarlierValueModel>{
            "key": "Bonus 43",
            "build": "1.23",
            "before": new GameText("+{% Sigil Speed"),
            "after": new GameText("}x Sigil EXP gains")
        }),
        new EarlierValueBase(7, <EarlierValueModel>{
            "key": "Bonus 48",
            "build": "1.23",
            "before": new GameText("+{% Medallion Chance"),
            "after": new GameText("}x Medallion Chance")
        }),
        new EarlierValueBase(8, <EarlierValueModel>{
            "key": "Bonus 49",
            "build": "1.23",
            "before": new GameText("+{% Breedability Rate"),
            "after": new GameText("}x Breedability Rate")
        }),
        new EarlierValueBase(9, <EarlierValueModel>{
            "key": "Bonus 53",
            "build": "1.23",
            "before": new GameText("+{% Summon XP multi"),
            "after": new GameText("}x Summon XP multi")
        }),
        new EarlierValueBase(10, <EarlierValueModel>{
            "key": "Bonus 55",
            "build": "1.23",
            "before": new GameText("+{% Spelunking Amber"),
            "after": new GameText("}x Spelunking Amber")
        }),
        new EarlierValueBase(11, <EarlierValueModel>{
            "key": "Bonus 62",
            "build": "1.23",
            "before": new GameText("+{% Minehead Currency"),
            "after": new GameText("}x Minehead Currency")
        }),
        new EarlierValueBase(12, <EarlierValueModel>{
            "key": "Bonus 63",
            "build": "1.23",
            "before": new GameText("+{% Research XP"),
            "after": new GameText("}x Research XP")
        }),
        new EarlierValueBase(13, <EarlierValueModel>{
            "key": "Bonus 67",
            "build": "1.23",
            "before": new GameText("+{% Sushi Bucks"),
            "after": new GameText("}x Sushi Bucks")
        }),
        new EarlierValueBase(14, <EarlierValueModel>{
            "key": "Bonus 68",
            "build": "1.23",
            "before": new GameText("+{% Fountain Speed"),
            "after": new GameText("}x Fountain Speed")
        }),
        new EarlierValueBase(15, <EarlierValueModel>{
            "key": "Bonus 72",
            "build": "1.23",
            "before": new GameText("+{% Jelly Bloodcells"),
            "after": new GameText("}x Jelly Bloodcells")
        })    
]
}
