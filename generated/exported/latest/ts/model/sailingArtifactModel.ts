import { GameText } from './gameText';

export interface SailingArtifactModel {
    name: GameText,
    baseBonus: number,
    baseFindChance: number,
    qtyBonus: number,
    bonus: GameText,
    ancientBonus: GameText,
    ancientBonusQty: number,
    eldritchBonus?: string,
    eldritchBonusQty?: number,
    sovereignBonus?: string,
    sovereignBonusQty?: number,
    omnipotentBonus?: string,
    omnipotentBonusQty?: number,
    transcendentBonus?: string,
    transcendentBonusQty?: number,
    verisimilitudeBonus?: string,
    verisimilitudeBonusQty?: number,
    mainCap?: number
}
