
import './ProgressIndicator.css'

interface ProgressIndicatorProps {
  value: number
  max?: number
  variant?: 'sage' | 'sky' | 'lavender' | 'peach' | 'butter'
  showLabel?: boolean
  label?: string
}

function ProgressIndicator({
  value,
  max = 100,
  variant = 'sage',
  showLabel = false,
  label = 'Progress',
}: ProgressIndicatorProps) {
  const safeMax = max > 0 ? max : 100
  const safeValue = Number.isFinite(value)
    ? Math.min(Math.max(value, 0), safeMax)
    : 0
  const percentage = (safeValue / safeMax) * 100

  return (
    <div className="progress-indicator">
      {showLabel && (
        <div className="progress-indicator__label">
          <span>{label}</span>
          <span>{Math.round(percentage)}%</span>
        </div>
      )}

      <div
        className="progress-indicator__track"
        role="progressbar"
        aria-label={label}
        aria-valuenow={safeValue}
        aria-valuemin={0}
        aria-valuemax={safeMax}
      >
        <div
          className={`progress-indicator__fill progress-indicator__fill--${variant}`}
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  )
}

export default ProgressIndicator
