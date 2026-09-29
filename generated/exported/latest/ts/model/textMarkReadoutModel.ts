import { TextMarkReadingModel } from './textMarkReadingModel';

export interface TextMarkReadoutModel {
    at: string,
    section: string,
    column: number,
    row?: string,
    named?: string,
    readings?: TextMarkReadingModel[]
}
