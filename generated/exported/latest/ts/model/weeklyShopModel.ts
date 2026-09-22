import { WeeklyShopSectionEnum } from '../enum/weeklyShopSectionEnum';
import { GameText } from './gameText';

export interface WeeklyShopModel {
    name: GameText,
    cost: number,
    internalName: string,
    description: GameText,
    grantsNamedItem: number,
    section?: WeeklyShopSectionEnum
}
