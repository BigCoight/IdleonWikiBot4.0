import { MarkReadingModel } from './markReadingModel';

export interface ReadoutModel {
    at: string,
    section: string,
    column: number,
    row?: string,
    named?: string,
    readings?: MarkReadingModel[]
}
