import type { KitchenTask, TaskStatus } from '../types/kitchenTask.ts'

// Temporary: replace both bodies with apiClient calls when /tasks is ready (Vladyslav).

const minutesFromNow = (minutes: number) => new Date(Date.now() + minutes * 60_000).toISOString()

let tasks: KitchenTask[] = [
  {
    taskId: 101,
    itemName: 'Burger Klasyczny',
    status: 'PENDING',
    tableId: 3,
    courseNumber: 1,
    guestNumber: 1,
    notes: 'bez cebuli',
    frozenPrepTimeMin: 15,
    suggestedStart: minutesFromNow(-5),
  },
  {
    taskId: 102,
    itemName: 'Burger Klasyczny',
    status: 'PENDING',
    tableId: 3,
    courseNumber: 1,
    guestNumber: 2,
    notes: '',
    frozenPrepTimeMin: 15,
    suggestedStart: minutesFromNow(3),
  },
  {
    taskId: 103,
    itemName: 'Sałatka Cezar',
    status: 'IN_PROGRESS',
    tableId: 5,
    courseNumber: 1,
    guestNumber: 1,
    notes: 'sos osobno',
    frozenPrepTimeMin: 8,
    suggestedStart: minutesFromNow(-2),
  },
  {
    taskId: 104,
    itemName: 'Zupa pomidorowa',
    status: 'READY',
    tableId: 1,
    courseNumber: 1,
    guestNumber: 1,
    notes: '',
    frozenPrepTimeMin: 5,
    suggestedStart: minutesFromNow(-10),
  },
  {
    taskId: 105,
    itemName: 'Pizza Margherita',
    status: 'PENDING',
    tableId: 5,
    courseNumber: 2,
    guestNumber: 3,
    notes: '',
    frozenPrepTimeMin: 12,
    suggestedStart: minutesFromNow(20),
  },
]

// Same transitions as the backend will allow (D2, D4); anything else is a 409 there.
const allowed: Partial<Record<TaskStatus, TaskStatus[]>> = {
  PENDING: ['IN_PROGRESS'],
  IN_PROGRESS: ['READY'],
  READY: ['IN_PROGRESS'],
}

export async function getTasks(): Promise<KitchenTask[]> {
  // A new array each time, like a real response, so React re-renders and delays tick.
  return [...tasks]
}

export async function updateTaskStatus(taskId: number, status: TaskStatus): Promise<void> {
  const task = tasks.find((t) => t.taskId === taskId)
  if (!task) throw new Error(`Zadanie #${taskId} nie istnieje.`)
  if (!allowed[task.status]?.includes(status)) {
    throw new Error(`Status zadania #${taskId} został już zmieniony.`)
  }
  tasks = tasks.map((t) => (t.taskId === taskId ? { ...t, status } : t))
}
