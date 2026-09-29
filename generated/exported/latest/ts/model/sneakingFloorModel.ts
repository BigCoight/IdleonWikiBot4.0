import { SneakingLootModel } from './sneakingLootModel';

export interface SneakingFloorModel {
    floor: number,
    doorHp: number,
    detection: number,
    coins: number,
    exp: number,
    loot?: SneakingLootModel[],
    bossYOffset: number,
    doorXOffset: number
}
