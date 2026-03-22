import { describe, it, expect } from 'vitest'
import { render, screen } from '@testing-library/react'
import PricingBadge from './PricingBadge'

describe('PricingBadge', () => {
  it('renders free badge', () => {
    render(<PricingBadge type="free" />)
    expect(screen.getByText('Free')).toBeInTheDocument()
  })

  it('renders paid badge with price', () => {
    render(<PricingBadge type="paid" price={9.99} />)
    expect(screen.getByText('Paid $9.99')).toBeInTheDocument()
  })

  it('renders subscription badge with price', () => {
    render(<PricingBadge type="subscription" price={29.99} />)
    expect(screen.getByText('Subscription $29.99/mo')).toBeInTheDocument()
  })

  it('renders freemium badge', () => {
    render(<PricingBadge type="freemium" />)
    expect(screen.getByText('Freemium')).toBeInTheDocument()
  })
})
