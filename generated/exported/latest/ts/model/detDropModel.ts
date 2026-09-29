import { DropRouteEnum } from '../enum/dropRouteEnum';

export interface DetDropModel {
    source: string,
    route: DropRouteEnum,
    chance: number,
    quantity: number,
    table?: string,
    rolls?: number
}
