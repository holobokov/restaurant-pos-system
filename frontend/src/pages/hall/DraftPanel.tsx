import { Button } from '../../components/Button.tsx'
import { EmptyState } from '../../components/EmptyState.tsx'
import { formatPrice } from '../../lib/format.ts'
import type { DraftLine } from './useDraft.ts'

interface DraftPanelProps {
  lines: DraftLine[]
  courseNumbers: number[]
  totalAmount: string
  tableId: number | null
  isSending: boolean
  onChangeQuantity: (lineId: number, change: number) => void
  onSetNotes: (lineId: number, notes: string) => void
  onSubmit: () => void
  onClear: () => void
}

/** Right-hand panel showing the draft order grouped by courses. */
export function DraftPanel({
  lines,
  courseNumbers,
  totalAmount,
  tableId,
  isSending,
  onChangeQuantity,
  onSetNotes,
  onSubmit,
  onClear,
}: DraftPanelProps) {
  const canSubmit = lines.length > 0 && tableId !== null && !isSending

  return (
    <aside className="rounded-xl border border-stone-200 bg-white p-4">
      <h2 className="text-lg font-semibold text-stone-900">Szkic zamówienia</h2>

      {lines.length === 0 ? (
        <div className="mt-4">
          <EmptyState>Wybierz dania z menu, aby utworzyć zamówienie.</EmptyState>
        </div>
      ) : (
        <div className="mt-4 space-y-5">
          {courseNumbers.map((courseNumber) => {
            const courseLines = lines.filter((line) => line.courseNumber === courseNumber)

            return (
              <div key={courseNumber} className="space-y-3">
                <div className="rounded-lg bg-stone-100 px-3 py-1.5 text-sm font-semibold text-stone-700">
                  Tura {courseNumber}
                </div>

                {courseLines.map((line) => (
                  <div
                    key={line.id}
                    className="space-y-2 rounded-xl border border-stone-200 bg-white p-3"
                  >
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <div className="font-semibold text-stone-900">{line.item.name}</div>
                        <div className="text-sm text-stone-600">
                          Gość {line.guestNumber} · {formatPrice(line.item.grossPrice)}
                        </div>
                      </div>

                      <div className="flex items-center gap-2">
                        <Button
                          variant="secondary"
                          size="icon"
                          onClick={() => onChangeQuantity(line.id, -1)}
                          aria-label={`Zmniejsz ilość: ${line.item.name}`}
                        >
                          −
                        </Button>
                        <span className="w-6 text-center text-sm font-semibold text-stone-900">
                          {line.quantity}
                        </span>
                        <Button
                          variant="secondary"
                          size="icon"
                          onClick={() => onChangeQuantity(line.id, 1)}
                          aria-label={`Zwiększ ilość: ${line.item.name}`}
                        >
                          +
                        </Button>
                      </div>
                    </div>

                    <input
                      type="text"
                      value={line.notes}
                      onChange={(e) => onSetNotes(line.id, e.target.value)}
                      placeholder="Uwagi dla kuchni"
                      className="h-11 w-full rounded-lg border border-stone-200 px-3 text-sm text-stone-900 placeholder:text-stone-400 focus:border-brand focus:outline-none"
                    />
                  </div>
                ))}
              </div>
            )
          })}

          <div className="border-t border-stone-200 pt-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-stone-600">Razem</span>
              <span className="text-xl font-bold text-stone-900">{formatPrice(totalAmount)}</span>
            </div>

            {tableId === null && (
              <p className="mt-2 text-sm text-amber-700">
                Wybierz numer stolika, aby zatwierdzić zamówienie.
              </p>
            )}

            <div className="mt-4 flex flex-col gap-2">
              <Button onClick={onSubmit} disabled={!canSubmit} className="w-full">
                {isSending ? 'Wysyłanie...' : 'Zatwierdź zamówienie'}
              </Button>
              <Button variant="secondary" onClick={onClear} disabled={isSending} className="w-full">
                Odrzuć szkic
              </Button>
            </div>
          </div>
        </div>
      )}
    </aside>
  )
}
