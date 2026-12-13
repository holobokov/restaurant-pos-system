export type TaskStatus = 'PENDING' | 'IN_PROGRESS' | 'READY' | 'SERVED' | 'CANCELLED'

/** One portion to prepare, from GET /tasks. */
export interface KitchenTask {
  taskId: number
  itemName: string
  status: TaskStatus
  tableId: number
  courseNumber: number
  guestNumber: number
  notes: string
  frozenPrepTimeMin: number
  /** When the kitchen should start, so the whole course is ready together. */
  suggestedStart: string
}
