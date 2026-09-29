import { BonusRouteEnum } from '../enum/bonusRouteEnum';

export interface StatBonusGrantModel {
    repository: string,
    key: string,
    name: string,
    path: string,
    text: string,
    route: BonusRouteEnum,
    confidence?: number
}
