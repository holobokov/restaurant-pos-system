import { useState } from 'react'
import type { MenuItem } from '../../types/menu.ts'

export interface DraftLine {
  id: number
  item: MenuItem
  quantity: number
  guestNumber: number
  courseNumber: number
  notes: string
}

/** Manages the waiter's draft order lines before sending to the kitchen. */
export function useDraft() {
  const [lines, setLines] = useState<DraftLine[]>([])
  const [nextId, setNextId] = useState(1)

  function add(item: MenuItem, guestNumber: number, courseNumber: number) {
    setLines((current) => {
      const existingIndex = current.findIndex(
        (line) =>
          line.item.id === item.id &&
          line.guestNumber === guestNumber &&
          line.courseNumber === courseNumber &&
          line.notes.trim() === '',
      )

      if (existingIndex !== -1) {
        return current.map((line, idx) =>
          idx === existingIndex ? { ...line, quantity: line.quantity + 1 } : line,
        )
      }

      const newLine: DraftLine = {
        id: nextId,
        item,
        quantity: 1,
        guestNumber,
        courseNumber,
        notes: '',
      }
      setNextId((id) => id + 1)
      return [...current, newLine]
    })
  }

  function changeQuantity(lineId: number, change: number) {
    setLines((current) =>
      current
        .map((line) => (line.id === lineId ? { ...line, quantity: line.quantity + change } : line))
        .filter((line) => line.quantity > 0),
    )
  }

  function setNotes(lineId: number, notes: string) {
    setLines((current) => current.map((line) => (line.id === lineId ? { ...line, notes } : line)))
  }

  function removeCourse(courseNumber: number) {
    setLines((current) => current.filter((line) => line.courseNumber !== courseNumber))
  }

  function clear() {
    setLines([])
  }

  const courseNumbers = Array.from(new Set(lines.map((line) => line.courseNumber))).sort(
    (a, b) => a - b,
  )

  const totalGrosze = lines.reduce(
    (sum, line) => sum + Math.round(Number(line.item.grossPrice) * 100) * line.quantity,
    0,
  )
  const totalAmount = (totalGrosze / 100).toFixed(2)

  return {
    lines,
    courseNumbers,
    totalAmount,
    add,
    changeQuantity,
    setNotes,
    removeCourse,
    clear,
  }
}
