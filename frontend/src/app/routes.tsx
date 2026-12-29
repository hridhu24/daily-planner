import { Navigate, type RouteObject } from 'react-router-dom'
import NotFoundPage from './pages/NotFoundPage'



export const routes: RouteObject[] = [
  {
    path: '/',
    element: <Navigate to="/dashboard" replace />,
  },
  {
    path: '/dashboard',
    lazy: async () => ({
      Component: (await import('./pages/DashboardPage')).default,
    }),
  },
  {
    path: '/habits',
    lazy: async () => ({
      Component: (await import('./pages/HabitsPage')).default,
    }),
  },
  {
    path: '/calendar',
    lazy: async () => ({
      Component: (await import('./pages/CalendarPage')).default,
    }),
  },
  {
    path: '/goals',
    lazy: async () => ({
      Component: (await import('./pages/GoalsPage')).default,
    }),
  },
  {
    path: '/library',
    lazy: async () => ({
      Component: (await import('./pages/LibraryPage')).default,
    }),
  },
  {
    path: '/settings',
    lazy: async () => ({
      Component: (await import('./pages/SettingsPage')).default,
    }),
  },
  {
    path: '*',
    element: <NotFoundPage />,
  },
]