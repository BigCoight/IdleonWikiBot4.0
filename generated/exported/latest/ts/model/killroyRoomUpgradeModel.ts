import { KillroyRoomDropModel } from './killroyRoomDropModel';
import { KillroyRoomTermModel } from './killroyRoomTermModel';

export interface KillroyRoomUpgradeModel {
    position: number,
    slot: number,
    name: string,
    picture: string,
    runsToUnlock: number,
    kind: string,
    formula: string,
    terms?: KillroyRoomTermModel[],
    needsLevel: boolean,
    atLevelOne: number,
    perLevel?: number,
    capLevel?: number,
    drops?: KillroyRoomDropModel[],
    itemCycle?: string[],
    offered: string
}
