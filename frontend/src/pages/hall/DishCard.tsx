import { formatPrice } from '../../lib/format.ts'
import type { MenuItem } from '../../types/menu.ts'

interface DishCardProps {
  item: MenuItem
  onAdd: (item: MenuItem) => void
}

/** Single clickable dish card in the menu catalog. */
export function DishCard({ item, onAdd }: DishCardProps) {
  return (
    <button
      type="button"
      onClick={() => onAdd(item)}
      className="flex min-h-11 w-full cursor-pointer flex-col justify-between rounded-xl border border-stone-200 bg-white p-4 text-left transition-colors hover:border-brand focus:border-brand focus:outline-none"
    >
      <div>
        <div className="font-semibold text-stone-900">{item.name}</div>
        <div className="mt-1 text-sm text-stone-600">{item.prepTimeMin} min</div>
      </div>

      <div className="mt-4 flex items-center justify-between">
        <span className="font-semibold text-stone-900">{formatPrice(item.grossPrice)}</span>
        <span className="flex size-8 items-center justify-center rounded-full bg-stone-100 text-lg font-medium text-brand">
          +
        </span>
      </div>
    </button>
  )
}
