import { Badge } from 'react-bootstrap'

const LABELS = {
  free: 'Free',
  freemium: 'Freemium',
  paid: 'Paid',
  subscription: 'Subscription',
}

const VARIANTS = {
  free: 'success',
  freemium: 'info',
  paid: 'warning',
  subscription: 'primary',
}

export default function PricingBadge({ type, price }) {
  return (
    <Badge bg={VARIANTS[type] || 'secondary'}>
      {LABELS[type] || type}
      {type === 'paid' && price > 0 && ` $${price}`}
      {type === 'subscription' && price > 0 && ` $${price}/mo`}
    </Badge>
  )
}
