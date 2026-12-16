import { GameText } from './gameText';

export interface GuildTaskListingModel {
    name: GameText,
    quantity: number,
    guildPoints: number,
    kind: string
}
