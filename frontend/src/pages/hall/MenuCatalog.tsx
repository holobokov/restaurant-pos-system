import { EmptyState } from '../../components/EmptyState.tsx'
import type { MenuItem } from '../../types/menu.ts'
import { DishCard } from './DishCard.tsx'

interface MenuCatalogProps {
  items: MenuItem[]
  onAdd: (item: MenuItem) => void
}

/** Menu items grouped by category. */
export function MenuCatalog({ items, onAdd }: MenuCatalogProps) {
  if (items.length === 0) {
    return <EmptyState>Brak dost�pnych da� w menu.</EmptyState>
  }

  const categories = Array.from(new Set(items.map((item) => item.category)))

  return (
    <div className="space-y-6">
      {categories.map((category) => {
        const categoryItems = items.filter((item) => item.category === category)

        return (
          <section key={category}>
            <h2 className="mb-3 text-lg font-semibold text-stone-900">{category}</h2>
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {categoryItems.map((item) => (
                <DishCard key={item.id} item={item} onAdd={onAdd} />
              ))}
            </div>
          </section>
        )
      })}
    </div>
  )
}
