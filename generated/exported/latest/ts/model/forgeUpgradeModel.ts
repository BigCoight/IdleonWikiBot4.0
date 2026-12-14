import { GameText } from './gameText';

export interface ForgeUpgradeModel {
    index: number,
    maxLevel: number,
    name?: GameText,
    description?: GameText
}
