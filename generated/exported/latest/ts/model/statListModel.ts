import { StatListGroupModel } from './statListGroupModel';
import { StatListPlaceModel } from './statListPlaceModel';

export interface StatListModel {
    name: string,
    rule: string,
    bonuses: string[],
    includes: string[],
    stacks?: string[],
    percent?: string[],
    groups?: StatListGroupModel[],
    placeRows?: StatListPlaceModel[],
    targetCodes?: Record<string, string>,
    raises?: Record<string, string>,
    onlyTarget?: string
}
