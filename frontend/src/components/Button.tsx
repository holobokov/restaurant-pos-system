import type { ComponentProps } from 'react'

const variants = {
  primary: 'bg-brand text-white hover:bg-brand-dark',
  secondary: 'border border-stone-300 bg-white text-stone-800 hover:bg-stone-100',
}

const sizes = {
  normal: 'h-11 px-4',
  /** Square button for a single character, e.g. + and - */
  icon: 'size-11 text-xl',
}

interface ButtonProps extends ComponentProps<'button'> {
  variant?: keyof typeof variants
  size?: keyof typeof sizes
}

/** Standard button. At least 44px high, so it is easy to tap on a tablet. */
export function Button({
  variant = 'primary',
  size = 'normal',
  type = 'button',
  className = '',
  ...props
}: ButtonProps) {
  return (
    <button
      type={type}
      className={`inline-flex shrink-0 cursor-pointer items-center justify-center rounded-lg font-medium transition-colors disabled:cursor-not-allowed disabled:opacity-50 ${variants[variant]} ${sizes[size]} ${className}`}
      {...props}
    />
  )
}
