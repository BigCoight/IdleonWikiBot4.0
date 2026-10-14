import { JusticeTestModel } from './justiceTestModel';

export interface JusticeChangeModel {
    stat?: string,
    mark?: string,
    value: string,
    when: JusticeTestModel[]
}
