import { NavLink, Outlet } from 'react-router'

const navItems = [
  { to: '/hall', label: 'Sala' },
  { to: '/kitchen', label: 'Kuchnia' },
]

/** Frame shared by every screen: top navigation + the current page below it. */
export function AppLayout() {
  return (
    <div className="flex min-h-dvh flex-col">
      <header className="sticky top-0 z-10 border-b border-stone-200 bg-white">
        <div className="flex h-16 items-center justify-between gap-4 px-4 sm:px-6">
          <span className="flex items-center gap-2.5 text-lg font-semibold whitespace-nowrap">
            <img src="/favicon.svg" alt="" className="hidden size-8 sm:block" />
            Restaurant POS
          </span>
          <nav aria-label="Główna nawigacja" className="flex gap-1">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  `flex h-11 items-center rounded-lg px-4 font-medium transition-colors ${
                    isActive ? 'bg-brand text-white' : 'text-stone-600 hover:bg-stone-100'
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        </div>
      </header>

      <main className="flex flex-1 flex-col">
        <Outlet />
      </main>
    </div>
  )
}
