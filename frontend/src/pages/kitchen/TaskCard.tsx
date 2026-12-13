import { Button } from '../../components/Button.tsx'
import { formatTime } from '../../lib/format.ts'
import type { KitchenTask, TaskStatus } from '../../types/kitchenTask.ts'
import { minutesLate, type StatusAction } from './taskStatus.ts'

interface TaskCardProps {
  task: KitchenTask
  actions: StatusAction[]
  /** True while any status change is being sent. */
  busy: boolean
  onStatusChange: (taskId: number, status: TaskStatus) => void
}

/** One portion on the KDS board. */
export function TaskCard({ task, actions, busy, onStatusChange }: TaskCardProps) {
  const late = task.status === 'PENDING' ? minutesLate(task.suggestedStart) : 0

  return (
    <article className="rounded-xl border border-stone-200 bg-white p-4">
      <h3 className="text-xl font-semibold">{task.itemName}</h3>

      {task.notes && (
        <p className="mt-2 rounded-lg bg-amber-100 px-3 py-2 font-medium text-amber-900">
          Uwagi: {task.notes}
        </p>
      )}

      <p className="mt-2">
        Stolik {task.tableId} · Tura {task.courseNumber} · Gość {task.guestNumber}
      </p>

      <p className="mt-1 text-sm text-stone-600">
        Start {formatTime(task.suggestedStart)} · {task.frozenPrepTimeMin} min · #{task.taskId}
      </p>

      {late > 0 && (
        <p className="mt-2 text-sm font-semibold text-red-700">Opóźniony start: {late} min</p>
      )}

      <div className="mt-3 flex gap-2">
        {actions.map((action) => (
          <Button
            key={action.to}
            variant={action.variant}
            disabled={busy}
            className="flex-1"
            onClick={() => onStatusChange(task.taskId, action.to)}
          >
            {action.label}
          </Button>
        ))}
      </div>
    </article>
  )
}
