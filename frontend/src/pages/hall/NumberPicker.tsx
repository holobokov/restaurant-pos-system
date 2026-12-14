interface NumberPickerProps {
  label: string
  numbers: number[]
  selected: number | null
  onSelect: (value: number) => void
  onAdd?: () => void
}

/** Row of tablet-friendly buttons to pick a table, guest or course number. */
export function NumberPicker({ label, numbers, selected, onSelect, onAdd }: NumberPickerProps) {
  return (
    <div className="flex flex-wrap items-center gap-2">
      <span className="w-16 text-sm font-medium text-stone-600">{label}</span>

      <div className="flex flex-wrap items-center gap-2">
        {numbers.map((num) => {
          const isSelected = selected === num
          return (
            <button
              key={num}
              type="button"
              onClick={() => onSelect(num)}
              className={`flex size-11 cursor-pointer items-center justify-center rounded-lg border text-sm font-semibold transition-colors ${
                isSelected
                  ? 'border-brand bg-brand text-white'
                  : 'border-stone-200 bg-white text-stone-800 hover:bg-stone-100'
              }`}
            >
              {num}
            </button>
          )
        })}

        {onAdd && (
          <button
            type="button"
            onClick={onAdd}
            aria-label={`Dodaj kolejny numer: ${label}`}
            className="flex size-11 cursor-pointer items-center justify-center rounded-lg border border-dashed border-stone-300 bg-white text-lg font-medium text-stone-600 transition-colors hover:border-brand hover:text-brand"
          >
            +
          </button>
        )}
      </div>
    </div>
  )
}
