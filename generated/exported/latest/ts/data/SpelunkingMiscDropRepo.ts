import { RuleFormulaModel } from '../model/ruleFormulaModel';
import { SpelunkingMiscDropModel } from '../model/spelunkingMiscDropModel';

export class SpelunkingMiscDropBase { constructor(public index: number, public data: SpelunkingMiscDropModel) { } }



export const initSpelunkingMiscDropRepo = () => {
    return [    
        new SpelunkingMiscDropBase(0, <SpelunkingMiscDropModel>{
            "haul": "Snail Mail",
            "share": 0.6,
            "upgrade": "A Bunch-of-Random-Junk-ly Find",
            "count": 1,
            "chance": {
                "fact": "spelunking_drop_rules",
                "rule": "MiscDropChance",
                "arguments": [],
                "bound": {}
            }
        }),
        new SpelunkingMiscDropBase(1, <SpelunkingMiscDropModel>{
            "haul": "Blinding Lantern",
            "share": 0.016,
            "upgrade": "A Bunch-of-Random-Junk-ly Find",
            "count": 1,
            "chance": {
                "fact": "spelunking_drop_rules",
                "rule": "MiscDropChance",
                "arguments": [],
                "bound": {}
            }
        }),
        new SpelunkingMiscDropBase(2, <SpelunkingMiscDropModel>{
            "haul": "Sigil Syrup",
            "share": 0.384,
            "upgrade": "A Bunch-of-Random-Junk-ly Find",
            "count": 1,
            "chance": {
                "fact": "spelunking_drop_rules",
                "rule": "MiscDropChance",
                "arguments": [],
                "bound": {}
            }
        })    
]
}
