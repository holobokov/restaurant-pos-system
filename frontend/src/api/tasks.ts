import type { KitchenTask, TaskStatus } from '../types/kitchenTask.ts'
import { apiClient } from './client.ts'

/** GET /tasks: portions that the kitchen has to prepare. */
export async function getTasks(): Promise<KitchenTask[]> {
  const response = await apiClient.get<KitchenTask[]>('/tasks')
  return response.data
}

/** PATCH /tasks/{id}/status */
export async function updateTaskStatus(taskId: number, status: TaskStatus): Promise<void> {
  await apiClient.patch(`/tasks/${taskId}/status`, { status })
}
