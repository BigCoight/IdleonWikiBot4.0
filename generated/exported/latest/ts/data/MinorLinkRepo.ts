import { GameText } from '../model/gameText';
import { MinorLinkModel } from '../model/minorLinkModel';
import { RuleFormulaModel } from '../model/ruleFormulaModel';

export class MinorLinkBase { constructor(public index: number, public data: MinorLinkModel) { } }



export const initMinorLinkRepo = () => {
    return [    
        new MinorLinkBase(0, <MinorLinkModel>{
            "applied": {
                "fact": "minor_link_rules",
                "rule": "DivMinorBonus",
                "arguments": [
                    0,
                    0
                ],
                "bound": {
                    "character": 0
                }
            },
            "shown": "1 + (1 + coralKidUpgrade / 100) * divinityLevel / (60 + divinityLevel)",
            "upgrade": new GameText("Divinity_Skill_Lv_boosts_Minor_Link_Bonuses_a_bit_more!_@_(Your_Divinity_LV_of_$_boosts_Minor_Link_Bonuses_by_^x)")
        })    
]
}
