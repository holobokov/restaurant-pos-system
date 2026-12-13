import { useState } from 'react'
import { getErrorMessage } from '../../api/client.ts'
import { getMenu } from '../../api/menu.ts'
import { createOrder } from '../../api/orders.ts'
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

interface StatusMessage {
  variant: 'success' | 'error'
  text: string
}

export function HallPage() {
  const menu = useApiData(getMenu)
  const draft = useDraft()

  const [tableId, setTableId] = useState<number | null>(null)
  const [guests, setGuests] = useState<number[]>([1])
  const [selectedGuest, setSelectedGuest] = useState<number>(1)
  const [courses, setCourses] = useState<number[]>([1])
  const [selectedCourse, setSelectedCourse] = useState<number>(1)
  const [isSending, setIsSending] = useState<boolean>(false)
  const [message, setMessage] = useState<StatusMessage | null>(null)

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
    setMessage(null)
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

  async function handleSubmit() {
    if (tableId === null) return

    setIsSending(true)
    setMessage(null)

    try {
      // One order is one course, so two courses in the draft make two requests.
      for (const courseNumber of draft.courseNumbers) {
        const lines = draft.lines.filter((line) => line.courseNumber === courseNumber)

        await createOrder({
          tableId,
          courseNumber,
          items: lines.map((line) => ({
            menuItemId: line.item.id,
            quantity: line.quantity,
            guestNumber: line.guestNumber,
            notes: line.notes.trim(),
          })),
        })

        draft.removeCourse(courseNumber)
      }

      setMessage({
        variant: 'success',
        text: `Stolik ${tableId}: zamówienie wysłane do kuchni.`,
      })
      handleResetOrder()
    } catch (error) {
      // Courses that were not sent stay in the draft, so the waiter can try again.
      setMessage({ variant: 'error', text: getErrorMessage(error) })
    } finally {
      setIsSending(false)
    }
  }

  return (
    <PageContainer title="Sala">
      {message && <Alert variant={message.variant}>{message.text}</Alert>}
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
            isSending={isSending}
            onChangeQuantity={draft.changeQuantity}
            onSetNotes={draft.setNotes}
            onSubmit={handleSubmit}
            onClear={handleResetOrder}
          />
        </div>
      )}
    </PageContainer>
  )
}
