import type { ReactNode } from 'react'

interface PageContainerProps {
  title: string
  /** Use the full screen width, e.g. for the KDS board. */
  wide?: boolean
  children: ReactNode
}

/** Page title + consistent width and spacing. Every page should be wrapped in it. */
export function PageContainer({ title, wide = false, children }: PageContainerProps) {
  return (
    <div className={`mx-auto w-full px-4 py-6 sm:px-6 ${wide ? '' : 'max-w-7xl'}`}>
      <h1 className="mb-6 text-2xl font-semibold">{title}</h1>
      {children}
    </div>
  )
}
