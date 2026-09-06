import { GameText } from './gameText';
import { PostOfficeUpgradeModel } from './postOfficeUpgradeModel';

export interface PostOfficeBoxModel {
    name: GameText,
    bonuses?: PostOfficeUpgradeModel[],
    maxLevel: number
}
