import { UnitEnum } from '../enum/unitEnum';

export interface ArcadeRewordingModel {
    build: string,
    effect: string,
    bonus?: string,
    unit?: UnitEnum
}
