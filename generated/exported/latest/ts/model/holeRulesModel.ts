import { GameText } from './gameText';

export interface HoleRulesModel {
    villagerDescriptions: GameText[],
    cavernTitles: GameText[],
    motherlodeEfficiencies: GameText[],
    motherlodeDrops: string[],
    motherlodeLayers: GameText[]
}
