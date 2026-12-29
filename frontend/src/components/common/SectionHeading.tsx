
import type { HTMLAttributes, ReactNode } from 'react'
import './SectionHeading.css'

interface SectionHeadingProps
  extends Omit<HTMLAttributes<HTMLDivElement>, 'title'> {
  title: string
  description?: string
  action?: ReactNode
}

function SectionHeading({
  title,
  description,
  action,
  className = '',
  ...props
}: SectionHeadingProps) {
  return (
    <div
      className={`section-heading ${className}`.trim()}
      {...props}
    >
      <div className="section-heading__text">
        <h2 className="section-heading__title">{title}</h2>
        {description && (
          <p className="section-heading__description">{description}</p>
        )}
      </div>

      {action && <div className="section-heading__action">{action}</div>}
    </div>
  )
}

export default SectionHeading
