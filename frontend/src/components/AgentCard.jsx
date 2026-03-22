import { Card } from 'react-bootstrap'
import { Link } from 'react-router-dom'
import PricingBadge from './PricingBadge'
import StarRating from './StarRating'

export default function AgentCard({ agent }) {
  return (
    <Card className="agent-card">
      <Card.Body>
        <div className="d-flex align-items-start mb-3">
          {agent.icon_url ? (
            <img src={agent.icon_url} alt={agent.name} className="agent-icon me-3" />
          ) : (
            <div className="agent-icon-placeholder me-3">
              {agent.name.charAt(0)}
            </div>
          )}
          <div className="flex-grow-1">
            <Card.Title className="mb-1">
              <Link to={`/agents/${agent.id}`} className="text-decoration-none text-dark">
                {agent.name}
              </Link>
            </Card.Title>
            <small className="text-muted">by {agent.creator?.username}</small>
          </div>
        </div>
        <Card.Text className="text-muted small mb-2">
          {agent.tagline || 'No description'}
        </Card.Text>
        <div className="d-flex justify-content-between align-items-center">
          <div>
            <StarRating value={Math.round(agent.avg_rating)} readonly size="0.9rem" />
            <small className="text-muted ms-1">
              ({agent.review_count})
            </small>
          </div>
          <PricingBadge type={agent.pricing_type} price={agent.price_amount} />
        </div>
        <div className="mt-2">
          <small className="text-muted">
            {agent.install_count} installs
          </small>
        </div>
      </Card.Body>
    </Card>
  )
}
