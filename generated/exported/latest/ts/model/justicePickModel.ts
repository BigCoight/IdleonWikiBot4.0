import { JusticeTestModel } from './justiceTestModel';

export interface JusticePickModel {
    cases?: number[],
    from?: number,
    to?: number,
    when: JusticeTestModel[]
}
