import type { ReactNode } from 'react'

const variants = {
  info: 'border-sky-200 bg-sky-50 text-sky-900',
  success: 'border-emerald-200 bg-emerald-50 text-emerald-900',
  error: 'border-red-200 bg-red-50 text-red-900',
}

interface AlertProps {
  variant: keyof typeof variants
  /** Space around the message. */
  className?: string
  children: ReactNode
}

/** Message for the user, e.g. "order sent" (success) or "no connection" (error). */
export function Alert({ variant, className = 'mb-6', children }: AlertProps) {
  return (
    <div
      role={variant === 'error' ? 'alert' : 'status'}
      className={`rounded-lg border px-4 py-3 ${variants[variant]} ${className}`}
    >
      {children}
    </div>
  )
}
