import { CelestialSkullFormulasModel } from '../model/celestialSkullFormulasModel';
import { RuleFormulaModel } from '../model/ruleFormulaModel';

export class CelestialSkullFormulasBase { constructor(public index: number, public data: CelestialSkullFormulasModel) { } }



export const initCelestialSkullCalculatorRepo = () => {
    return [    
        new CelestialSkullFormulasBase(0, <CelestialSkullFormulasModel>{
            "kills": {
                "fact": "celestial_skull_rules",
                "rule": "Celestial_KillsREQ",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            },
            "crystalSkulls": {
                "fact": "celestial_skull_rules",
                "rule": "Celestial_SkullsReq",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            },
            "dropOdds": {
                "fact": "celestial_skull_rules",
                "rule": "Celestial_SkullDR",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            },
            "rolledBy": "Drop_Rarity"
        })    
]
}
