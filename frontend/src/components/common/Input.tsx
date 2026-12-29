
import type { InputHTMLAttributes } from 'react'
import './Input.css'

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string
  error?: string
}

function Input({
  label,
  error,
  id,
  className = '',
  ...props
}: InputProps) {
  const inputId = id ?? props.name

  return (
    <div className="form-field">
      {label && inputId && (
        <label className="form-field__label" htmlFor={inputId}>
          {label}
        </label>
      )}

      <input
        id={inputId}
        className={`form-field__control ${error ? 'form-field__control--error' : ''} ${className}`.trim()}
        aria-invalid={Boolean(error)}
        aria-describedby={error && inputId ? `${inputId}-error` : undefined}
        {...props}
      />

      {error && (
        <p className="form-field__error" id={`${inputId}-error`}>
          {error}
        </p>
      )}
    </div>
  )
}

export default Input
