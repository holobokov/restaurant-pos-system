import { useState } from 'react'
import { getMenu } from '../../api/menu.ts'
import { Alert } from '../../components/Alert.tsx'
import { EmptyState } from '../../components/EmptyState.tsx'
import { PageContainer } from '../../components/PageContainer.tsx'
import { useApiData } from '../../lib/useApiData.ts'
import type { MenuItem } from '../../types/menu.ts'
import { DraftPanel } from './DraftPanel.tsx'
import { MenuCatalog } from './MenuCatalog.tsx'
import { NumberPicker } from './NumberPicker.tsx'
import { useDraft } from './useDraft.ts'

const TABLE_NUMBERS = [1, 2, 3, 4, 5, 6, 7, 8]

export function HallPage() {
  const menu = useApiData(getMenu)
  const draft = useDraft()

  const [tableId, setTableId] = useState<number | null>(null)
  const [guests, setGuests] = useState<number[]>([1])
  const [selectedGuest, setSelectedGuest] = useState<number>(1)
  const [courses, setCourses] = useState<number[]>([1])
  const [selectedCourse, setSelectedCourse] = useState<number>(1)

  function handleAddGuest() {
    const next = guests.length + 1
    setGuests([...guests, next])
    setSelectedGuest(next)
  }

  function handleAddCourse() {
    const next = courses.length + 1
    setCourses([...courses, next])
    setSelectedCourse(next)
  }

  function handleAddDish(item: MenuItem) {
    draft.add(item, selectedGuest, selectedCourse)
  }

  function handleResetOrder() {
    draft.clear()
    setTableId(null)
    setGuests([1])
    setSelectedGuest(1)
    setCourses([1])
    setSelectedCourse(1)
  }

  function handleSubmitPlaceholder() {
    if (tableId === null) return
    console.log('Draft ready to submit:', { tableId, lines: draft.lines })
  }

  return (
    <PageContainer title="Sala">
      {menu.error && <Alert variant="error">{menu.error}</Alert>}

      {!menu.data && !menu.error && <EmptyState>Wczytywanie menu...</EmptyState>}

      {menu.data && (
        <div className="grid items-start gap-6 md:grid-cols-[1fr_22rem]">
          <div className="space-y-6">
            <div className="space-y-3 rounded-xl border border-stone-200 bg-white p-4">
              <NumberPicker
                label="Stolik"
                numbers={TABLE_NUMBERS}
                selected={tableId}
                onSelect={setTableId}
              />
              <NumberPicker
                label="Gość"
                numbers={guests}
                selected={selectedGuest}
                onSelect={setSelectedGuest}
                onAdd={handleAddGuest}
              />
              <NumberPicker
                label="Tura"
                numbers={courses}
                selected={selectedCourse}
                onSelect={setSelectedCourse}
                onAdd={handleAddCourse}
              />
            </div>

            <MenuCatalog
              items={menu.data.filter((item) => item.isAvailable)}
              onAdd={handleAddDish}
            />
          </div>

          <DraftPanel
            lines={draft.lines}
            courseNumbers={draft.courseNumbers}
            totalAmount={draft.totalAmount}
            tableId={tableId}
            isSending={false}
            onChangeQuantity={draft.changeQuantity}
            onSetNotes={draft.setNotes}
            onSubmit={handleSubmitPlaceholder}
            onClear={handleResetOrder}
          />
        </div>
      )}
    </PageContainer>
  )
}
