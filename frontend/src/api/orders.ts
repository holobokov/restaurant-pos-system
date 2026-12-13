import type { CreatedOrder, NewOrder } from '../types/order.ts'
import { apiClient } from './client.ts'

/** POST /orders: sends one confirmed course to the kitchen. */
export async function createOrder(order: NewOrder): Promise<CreatedOrder> {
  const response = await apiClient.post<CreatedOrder>('/orders', order)
  return response.data
}
