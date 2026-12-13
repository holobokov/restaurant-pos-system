/** One dish from GET /menu (MenuItemDTO on the backend). */
export interface MenuItem {
  id: number
  name: string
  category: string
  /** Decimal sent as a string, e.g. "32.00", so no cents are lost. */
  grossPrice: string
  prepTimeMin: number
  zoneId: number
  isAvailable: boolean
}
