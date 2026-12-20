import { GameText } from './gameText';

export interface ForgeOreModel {
    item: string,
    bar: string,
    barName: GameText,
    oresPerBar: number,
    secondsPerBar: number
}
