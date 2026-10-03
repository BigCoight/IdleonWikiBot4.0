import { QuantityStepModel } from './quantityStepModel';
import { TypeRuleModel } from './typeRuleModel';

export interface ClassRollModel {
    chance: number,
    most: number,
    excluded: string[],
    excludedMap?: number,
    itemPrefix: string,
    types?: TypeRuleModel,
    quantities?: QuantityStepModel[]
}
