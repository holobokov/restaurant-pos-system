import { getMenu } from '../../api/menu.ts'
import { Alert } from '../../components/Alert.tsx'
import { EmptyState } from '../../components/EmptyState.tsx'
import { PageContainer } from '../../components/PageContainer.tsx'
import { useApiData } from '../../lib/useApiData.ts'
import type { MenuItem } from '../../types/menu.ts'
import { MenuCatalog } from './MenuCatalog.tsx'

export function HallPage() {
  const menu = useApiData(getMenu)

  function handleAdd(item: MenuItem) {
    // Draft cart handling will be added in the next step.
    console.log('Selected dish:', item.name)
  }

  return (
    <PageContainer title="Sala">
      {menu.error && <Alert variant="error">{menu.error}</Alert>}

      {!menu.data && !menu.error && <EmptyState>Wczytywanie menu...</EmptyState>}

      {menu.data && (
        <div className="grid items-start gap-6 md:grid-cols-[1fr_20rem]">
          <MenuCatalog items={menu.data.filter((item) => item.isAvailable)} onAdd={handleAdd} />

          <aside className="rounded-xl border border-stone-200 bg-white p-4">
            <h2 className="text-lg font-semibold text-stone-900">Szkic zam�wienia</h2>
            <p className="mt-2 text-sm text-stone-600">Koszyk pojawi si� w kolejnym kroku.</p>
          </aside>
        </div>
      )}
    </PageContainer>
  )
}
