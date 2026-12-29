
import './LoadingState.css'

interface LoadingStateProps {
  label?: string
  fullHeight?: boolean
}

function LoadingState({
  label = 'Loading...',
  fullHeight = false,
}: LoadingStateProps) {
  return (
    <div
      className={`loading-state${fullHeight ? ' loading-state--full-height' : ''}`}
      role="status"
      aria-live="polite"
    >
      <span className="loading-state__spinner" aria-hidden="true" />
      <span className="loading-state__label">{label}</span>
    </div>
  )
}

export default LoadingState
