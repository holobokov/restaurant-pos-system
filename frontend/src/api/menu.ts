import type { MenuItem } from '../types/menu.ts'
import { apiClient } from './client.ts'

/** GET /menu: list of available dishes. */
export async function getMenu(): Promise<MenuItem[]> {
  const response = await apiClient.get<MenuItem[]>('/menu')
  return response.data
}
