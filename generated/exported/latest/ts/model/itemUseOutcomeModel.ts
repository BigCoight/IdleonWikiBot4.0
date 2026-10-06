import { AccountSettingModel } from './accountSettingModel';
import { AccountTestModel } from './accountTestModel';
import { RollRangeModel } from './rollRangeModel';

export interface ItemUseOutcomeModel {
    index: number,
    item?: string,
    family?: string,
    familyLow?: number,
    familyHigh?: number,
    familyExcept?: string[],
    itemComputed?: string,
    monster?: string,
    spawns?: boolean,
    spawnCount?: number,
    quantity?: number,
    quantityLow?: number,
    quantityHigh?: number,
    quantityComputed?: string,
    chance?: number,
    ranges?: RollRangeModel[],
    picks?: string[],
    states?: string[],
    grants?: string[],
    accountTests?: AccountTestModel[],
    accountSettings?: AccountSettingModel[],
    used: string,
    accountSlot?: number,
    times?: number,
    timesLow?: number,
    timesHigh?: number,
    timesComputed?: string,
    itemPool?: string[]
}
