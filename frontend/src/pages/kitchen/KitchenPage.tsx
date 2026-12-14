import { useEffect, useState } from 'react'
import { getErrorMessage } from '../../api/client.ts'
import { getTasks, updateTaskStatus } from '../../api/tasks.ts'
import { Alert } from '../../components/Alert.tsx'
import { EmptyState } from '../../components/EmptyState.tsx'
import { PageContainer } from '../../components/PageContainer.tsx'
import { useApiData } from '../../lib/useApiData.ts'
import type { TaskStatus } from '../../types/kitchenTask.ts'
import { TaskCard } from './TaskCard.tsx'
import { columns } from './taskStatus.ts'

/** Screens must be in sync within 2 s (WPF-01). */
const REFRESH_MS = 2000

/** KDS board: tasks in three status columns, refreshed automatically. */
export function KitchenPage() {
  const { data: tasks, error, reload } = useApiData(getTasks)
  // Kept apart from `error`, so the next poll does not hide a failed change before it is read.
  const [updateError, setUpdateError] = useState<string>()
  // One change at a time: a second click while one is sending would race it.
  const [isSending, setIsSending] = useState(false)

  // shortcut: a slow poll can land after a newer one and show old data for 2 s; fine on localhost.
  useEffect(() => {
    const timer = setInterval(reload, REFRESH_MS)
    return () => clearInterval(timer)
  }, [reload])

  async function handleStatusChange(taskId: number, status: TaskStatus) {
    setIsSending(true)
    try {
      await updateTaskStatus(taskId, status)
      setUpdateError(undefined)
    } catch (e) {
      setUpdateError(getErrorMessage(e))
    }
    await reload()
    setIsSending(false)
  }

  return (
    <PageContainer title="Kuchnia" wide>
      {error && <Alert variant="error">{error}</Alert>}
      {updateError && <Alert variant="error">{updateError}</Alert>}

      {!tasks && !error && <EmptyState>Wczytywanie zadań...</EmptyState>}

      {tasks && (
        <div className="grid items-start gap-6 md:grid-cols-3">
          {columns.map((column) => {
            const columnTasks = tasks
              .filter((task) => task.status === column.status)
              .toSorted((a, b) => Date.parse(a.suggestedStart) - Date.parse(b.suggestedStart))

            return (
              <section key={column.status}>
                <h2 className="mb-3 flex items-center gap-2 text-lg font-semibold">
                  <span className={`size-3 rounded-full ${column.color}`} aria-hidden />
                  {column.label} ({columnTasks.length})
                </h2>
                <div className="flex flex-col gap-3">
                  {columnTasks.length === 0 && <EmptyState>Brak zadań</EmptyState>}
                  {columnTasks.map((task) => (
                    <TaskCard
                      key={task.taskId}
                      task={task}
                      actions={column.actions}
                      busy={isSending}
                      onStatusChange={handleStatusChange}
                    />
                  ))}
                </div>
              </section>
            )
          })}
        </div>
      )}
    </PageContainer>
  )
}
