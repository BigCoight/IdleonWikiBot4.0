import { JusticeTestModel } from './justiceTestModel';

export interface JusticeLooseChangeModel {
    stat?: string,
    mark?: string,
    value: string,
    when: JusticeTestModel[],
    at: number
}
