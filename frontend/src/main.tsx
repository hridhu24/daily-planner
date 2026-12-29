
import './styles/tokens.css'
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter } from 'react-router-dom'
import AppRouter from './app/AppRouter'
import { DataRefreshProvider } from './app/DataRefreshProvider'
import './index.css'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <DataRefreshProvider>
        <AppRouter />
      </DataRefreshProvider>
    </BrowserRouter>
  </StrictMode>,
)
