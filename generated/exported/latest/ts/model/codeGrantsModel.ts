import { CodeGrantModel } from './codeGrantModel';

export interface CodeGrantsModel {
    item: string,
    displayName?: string,
    grants?: CodeGrantModel[]
}
