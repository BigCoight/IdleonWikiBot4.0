import { CardDropRulesModel } from '../model/cardDropRulesModel';
import { CardHoursModel } from '../model/cardHoursModel';
import { RuleFormulaModel } from '../model/ruleFormulaModel';

export class CardDropRulesBase { constructor(public index: number, public data: CardDropRulesModel) { } }



export const initCardDropRulesRepo = () => {
    return [    
        new CardDropRulesBase(0, <CardDropRulesModel>{
            "multi": {
                "fact": "card_chance_rules",
                "rule": "CardChanceMulti",
                "arguments": [],
                "bound": {}
            },
            "unfound": {
                "fact": "card_drop_sites",
                "rule": "CardUnfoundChance",
                "arguments": [],
                "bound": {}
            },
            "table": {
                "fact": "card_drop_sites",
                "rule": "CardTableChance",
                "arguments": [],
                "bound": {}
            },
            "kill": {
                "fact": "card_drop_sites",
                "rule": "CardKillChance",
                "arguments": [],
                "bound": {}
            },
            "hours": [
                {
                    "skill": "Fighting",
                    "rule": {
                        "fact": "card_drop_sites",
                        "rule": "CardHours_Fighting",
                        "arguments": [],
                        "bound": {}
                    }
                },
                {
                    "skill": "Mining",
                    "rule": {
                        "fact": "card_drop_sites",
                        "rule": "CardHours_Mining",
                        "arguments": [],
                        "bound": {}
                    }
                },
                {
                    "skill": "Fishing",
                    "rule": {
                        "fact": "card_drop_sites",
                        "rule": "CardHours_Fishing",
                        "arguments": [],
                        "bound": {}
                    }
                },
                {
                    "skill": "Cooking",
                    "rule": {
                        "fact": "card_drop_sites",
                        "rule": "CardHours_Cooking",
                        "arguments": [],
                        "bound": {}
                    }
                }
            ]
        })    
]
}
