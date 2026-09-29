import { DropTableSourceEntryModel } from './dropTableSourceEntryModel';

export interface DropTableSourceModel {
    name: string,
    sources?: DropTableSourceEntryModel[]
}
