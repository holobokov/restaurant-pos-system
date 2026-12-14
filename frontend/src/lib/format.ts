const priceFormat = new Intl.NumberFormat('pl-PL', { style: 'currency', currency: 'PLN' })
const timeFormat = new Intl.DateTimeFormat('pl-PL', { hour: '2-digit', minute: '2-digit' })

/** "32.00" or 32 -> "32,00 zł" */
export function formatPrice(value: string | number): string {
  return priceFormat.format(Number(value))
}

/** "2026-12-12T18:05:00" -> "18:05" */
export function formatTime(isoDate: string): string {
  return timeFormat.format(new Date(isoDate))
}
