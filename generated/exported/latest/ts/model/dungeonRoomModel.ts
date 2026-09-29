import { GameText } from './gameText';

export interface DungeonRoomModel {
    index: number,
    nodes: string,
    nodeNeighbours: string,
    nodeNeighbourTypes: string,
    nodeConnectorX: string,
    layout: string,
    description: GameText,
    monsterSpawn: string,
    wazamScore?: number,
    passScore?: number,
    background: number
}
