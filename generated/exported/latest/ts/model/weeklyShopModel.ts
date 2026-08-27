import { WeeklyShopSectionEnum } from '../enum/weeklyShopSectionEnum';

export interface WeeklyShopModel {
    name: string,
    cost: number,
    internalName: string,
    description: string,
    x1: number,
    section?: WeeklyShopSectionEnum
}
