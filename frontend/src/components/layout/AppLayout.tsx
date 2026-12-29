
import { useState } from 'react'
import { NavLink, Outlet, useLocation } from 'react-router-dom'
import {
  LayoutDashboard,
  CheckSquare,
  CalendarDays,
  Target,
  BookOpen,
  Settings,
  Plus,
  X,
} from 'lucide-react'
import './AppLayout.css'

const navigationItems = [
  { label: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
  { label: 'Habits', path: '/habits', icon: CheckSquare },
  { label: 'Calendar', path: '/calendar', icon: CalendarDays },
  { label: 'Goals', path: '/goals', icon: Target },
  { label: 'Library', path: '/library', icon: BookOpen },
]

const pageTitles: Record<string, string> = {
  '/dashboard': 'Dashboard',
  '/habits': 'Habits',
  '/calendar': 'Calendar',
  '/goals': 'Goals',
  '/library': 'Library',
  '/settings': 'Settings',
}

const quickAddItems = [
  'New habit',
  'New task',
  'New calendar event',
  'New goal',
  'Add book',
  'Log water',
]

function AppLayout() {
  const location = useLocation()
  const [quickAddOpen, setQuickAddOpen] = useState(false)

  const pageTitle = pageTitles[location.pathname] ?? 'Daily Planner'

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <NavLink
          to="/dashboard"
          className="app-brand"
          aria-label="Daily Planner home"
        >
          <span className="brand-mark">d</span>
        </NavLink>

        <nav className="sidebar-navigation" aria-label="Main navigation">
          {navigationItems.map(({ label, path, icon: Icon }) => (
            <NavLink
              key={path}
              to={path}
              aria-label={label}
              title={label}
              className={({ isActive }) =>
                `sidebar-link${isActive ? ' active' : ''}`
              }
            >
              <Icon size={21} strokeWidth={1.8} />
            </NavLink>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <NavLink
            to="/settings"
            aria-label="Settings"
            title="Settings"
            className={({ isActive }) =>
              `sidebar-link${isActive ? ' active' : ''}`
            }
          >
            <Settings size={21} strokeWidth={1.8} />
          </NavLink>
        </div>
      </aside>

      <main className="main-area">
        <header className="page-header">
          <div>
            <p className="page-header-eyebrow">YOUR PERSONAL SPACE</p>
            <h1>{pageTitle}</h1>
          </div>

          <div className="quick-add-container">
            <button
              type="button"
              className="quick-add-button"
              aria-expanded={quickAddOpen}
              aria-haspopup="true"
              onClick={() => setQuickAddOpen((open) => !open)}
            >
              {quickAddOpen ? <X size={18} /> : <Plus size={18} />}
              <span>Quick add</span>
            </button>

            {quickAddOpen && (
              <div className="quick-add-menu" role="menu">
                {quickAddItems.map((item) => (
                  <button
                    key={item}
                    type="button"
                    role="menuitem"
                    onClick={() => setQuickAddOpen(false)}
                  >
                    {item}
                  </button>
                ))}
              </div>
            )}
          </div>
        </header>

        <section className="page-content">
          <Outlet />
        </section>
      </main>
    </div>
  )
}

export default AppLayout
