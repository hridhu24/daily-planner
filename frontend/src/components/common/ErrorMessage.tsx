
import { AlertCircle } from 'lucide-react'
import './ErrorMessage.css'

interface ErrorMessageProps {
  message: string
  title?: string
}

function ErrorMessage({
  message,
  title = 'Something went wrong',
}: ErrorMessageProps) {
  return (
    <div className="error-message" role="alert">
      <AlertCircle size={20} aria-hidden="true" />

      <div>
        <h3 className="error-message__title">{title}</h3>
        <p className="error-message__description">{message}</p>
      </div>
    </div>
  )
}

export default ErrorMessage
