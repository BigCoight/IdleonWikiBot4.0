import { GameText } from './gameText';
import { PostOfficeUpgradeModel } from './postOfficeUpgradeModel';

export interface PostOfficeBoxRowModel {
    name: GameText,
    bonuses?: PostOfficeUpgradeModel[],
    maxLevel: number,
    mostBoxes?: number,
    atMost?: number[]
}
