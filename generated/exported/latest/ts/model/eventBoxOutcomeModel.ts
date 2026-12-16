import { AccountSettingModel } from './accountSettingModel';
import { AccountTestModel } from './accountTestModel';
import { BoxCounterModel } from './boxCounterModel';
import { BoxRarePrizeModel } from './boxRarePrizeModel';
import { CardTestModel } from './cardTestModel';
import { RollRangeModel } from './rollRangeModel';
import { SpawnedStatModel } from './spawnedStatModel';

export interface EventBoxOutcomeModel {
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
    cardTests?: CardTestModel[],
    accountSettings?: AccountSettingModel[],
    box: string,
    trigger: string,
    opensWith: string,
    counter?: BoxCounterModel,
    rare?: BoxRarePrizeModel,
    spawned?: Record<string, SpawnedStatModel>
}
