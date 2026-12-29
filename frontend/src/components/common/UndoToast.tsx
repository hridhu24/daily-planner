
import { useEffect, useState } from 'react'
import { RotateCcw, X } from 'lucide-react'
import './UndoToast.css'

interface UndoToastProps {
  message: string
  onUndo: () => void
  onDismiss: () => void
  duration?: number
}

function UndoToast({
  message,
  onUndo,
  onDismiss,
  duration = 10000,
}: UndoToastProps) {
  const [remaining, setRemaining] = useState(duration)

  useEffect(() => {
    const startedAt = Date.now()

    const interval = window.setInterval(() => {
      const elapsed = Date.now() - startedAt
      const remainingTime = Math.max(duration - elapsed, 0)

      setRemaining(remainingTime)

      if (remainingTime === 0) {
        onDismiss()
      }
    }, 100)

    return () => window.clearInterval(interval)
  }, [duration, onDismiss])

  const progress = Math.max(0, (remaining / duration) * 100)

  return (
    <div className="undo-toast" role="status" aria-live="polite">
      <div className="undo-toast__content">
        <span className="undo-toast__message">{message}</span>

        <button
          type="button"
          className="undo-toast__action"
          onClick={onUndo}
        >
          <RotateCcw size={15} />
          Undo
        </button>

        <button
          type="button"
          className="undo-toast__dismiss"
          aria-label="Dismiss undo notification"
          onClick={onDismiss}
        >
          <X size={17} />
        </button>
      </div>

      <div className="undo-toast__track">
        <div
          className="undo-toast__progress"
          style={{ width: `${progress}%` }}
        />
      </div>
    </div>
  )
}

export default UndoToast
