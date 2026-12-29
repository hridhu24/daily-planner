
import type { SelectHTMLAttributes } from 'react'
import './Input.css'

interface SelectOption {
  label: string
  value: string
}

interface SelectProps extends SelectHTMLAttributes<HTMLSelectElement> {
  label?: string
  error?: string
  options: SelectOption[]
  placeholder?: string
}

function Select({
  label,
  error,
  options,
  placeholder,
  id,
  className = '',
  ...props
}: SelectProps) {
  const selectId = id ?? props.name

  return (
    <div className="form-field">
      {label && selectId && (
        <label className="form-field__label" htmlFor={selectId}>
          {label}
        </label>
      )}

      <select
        id={selectId}
        className={`form-field__control ${error ? 'form-field__control--error' : ''} ${className}`.trim()}
        aria-invalid={Boolean(error)}
        aria-describedby={error && selectId ? `${selectId}-error` : undefined}
        {...props}
      >
        {placeholder && <option value="">{placeholder}</option>}

        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>

      {error && (
        <p className="form-field__error" id={`${selectId}-error`}>
          {error}
        </p>
      )}
    </div>
  )
}

export default Select
