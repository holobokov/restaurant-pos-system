export interface NewOrderItem {
  menuItemId: number
  quantity: number
  guestNumber: number
  notes: string
}

/** Body of POST /orders: one course for one table. */
export interface NewOrder {
  tableId: number
  courseNumber: number
  items: NewOrderItem[]
}

/** Response of POST /orders, only the field we need. */
export interface CreatedOrder {
  id: number
}
