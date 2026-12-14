import { createBrowserRouter, Navigate } from 'react-router'
import { AppLayout } from './components/AppLayout.tsx'
import { HallPage } from './pages/hall/HallPage.tsx'
import { KitchenPage } from './pages/kitchen/KitchenPage.tsx'
import { NotFoundPage } from './pages/NotFoundPage.tsx'

// All screens of the app. New screen = new line in `children`
// (and a link in AppLayout if it should be visible in the navigation).
export const router = createBrowserRouter([
  {
    path: '/',
    element: <AppLayout />,
    children: [
      { index: true, element: <Navigate to="/hall" replace /> },
      { path: 'hall', element: <HallPage /> },
      { path: 'kitchen', element: <KitchenPage /> },
      { path: '*', element: <NotFoundPage /> },
    ],
  },
])
