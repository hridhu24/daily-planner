
import type { HTMLAttributes, ReactNode } from 'react'
import './Card.css'

interface CardProps extends HTMLAttributes<HTMLDivElement> {
  children: ReactNode
  variant?: 'default' | 'sage' | 'sky' | 'lavender' | 'peach' | 'butter'
  padding?: 'compact' | 'default' | 'comfortable'
}

function Card({
  children,
  variant = 'default',
  padding = 'default',
  className = '',
  ...props
}: CardProps) {
  const classes = [
    'card',
    `card--${variant}`,
    `card--padding-${padding}`,
    className,
  ]
    .filter(Boolean)
    .join(' ')

  return (
    <div className={classes} {...props}>
      {children}
    </div>
  )
}

export default Card
