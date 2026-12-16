import { TaskTabModel } from '../model/taskTabModel';

export class TaskTabBase { constructor(public index: number, public data: TaskTabModel) { } }



export const initTaskTabRepo = () => {
    return [    
        new TaskTabBase(0, <TaskTabModel>{
            "tab": 2,
            "unlocks": 7
        }),
        new TaskTabBase(1, <TaskTabModel>{
            "tab": 3,
            "unlocks": 22
        }),
        new TaskTabBase(2, <TaskTabModel>{
            "tab": 4,
            "unlocks": 60
        }),
        new TaskTabBase(3, <TaskTabModel>{
            "tab": 5,
            "unlocks": 90
        }),
        new TaskTabBase(4, <TaskTabModel>{
            "tab": 6,
            "unlocks": 106
        }),
        new TaskTabBase(5, <TaskTabModel>{
            "tab": 7,
            "unlocks": 119
        })    
]
}
