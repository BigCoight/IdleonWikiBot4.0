import { WeeklyShopSectionEnum } from '../enum/weeklyShopSectionEnum';
import { GameText } from './gameText';

export interface WeeklyBossShopModel {
    name: GameText,
    cost: number,
    internalName: string,
    description: GameText,
    grantsNamedItem: number,
    section?: WeeklyShopSectionEnum
}
