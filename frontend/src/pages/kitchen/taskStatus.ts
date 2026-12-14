import type { TaskStatus } from '../../types/kitchenTask.ts'

export interface StatusAction {
  label: string
  to: TaskStatus
  variant: 'primary' | 'secondary'
}

export interface BoardColumn {
  status: TaskStatus
  /** Polish names from the WSS (D1). */
  label: string
  color: string
  actions: StatusAction[]
}

/** The three KDS columns in display order, with the buttons each card gets (D2, D4). */
export const columns: BoardColumn[] = [
  {
    status: 'PENDING',
    label: 'Oczekuje',
    color: 'bg-amber-500',
    actions: [{ label: 'Rozpocznij', to: 'IN_PROGRESS', variant: 'secondary' }],
  },
  {
    status: 'IN_PROGRESS',
    label: 'W przygotowaniu',
    color: 'bg-sky-600',
    actions: [{ label: 'Gotowe', to: 'READY', variant: 'primary' }],
  },
  {
    status: 'READY',
    label: 'Gotowa',
    color: 'bg-emerald-600',
    actions: [{ label: 'Cofnij', to: 'IN_PROGRESS', variant: 'secondary' }],
  },
]

/** Full minutes after the suggested start, 0 when there is still time (E2). */
export function minutesLate(suggestedStart: string, now = Date.now()): number {
  return Math.max(0, Math.floor((now - Date.parse(suggestedStart)) / 60_000))
}
