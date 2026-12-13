import type { ReactNode } from 'react'

/** Shown in place of content: nothing to display yet, or still loading. */
export function EmptyState({ children }: { children: ReactNode }) {
  return (
    <p className="rounded-lg border border-dashed border-stone-300 px-4 py-8 text-center text-stone-600">
      {children}
    </p>
  )
}
