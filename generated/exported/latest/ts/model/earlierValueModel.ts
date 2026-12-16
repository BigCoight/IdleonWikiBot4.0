import { GameText } from './gameText';

export interface EarlierValueModel {
    key: string,
    build: string,
    before?: GameText | boolean | number,
    after?: GameText | boolean | number
}
