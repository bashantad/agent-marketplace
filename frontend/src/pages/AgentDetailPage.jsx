import { useState, useEffect } from 'react'
import { useParams, Link } from 'react-router-dom'
import { Container, Row, Col, Button, Badge, Card, Alert } from 'react-bootstrap'
import { agentAPI, reviewAPI } from '../api'
import { useAuth } from '../contexts/AuthContext'
import StarRating from '../components/StarRating'
import PricingBadge from '../components/PricingBadge'
import AgentScreenshots from '../components/AgentScreenshots'
import ReviewCard from '../components/ReviewCard'
import ReviewForm from '../components/ReviewForm'

export default function AgentDetailPage() {
  const { id } = useParams()
  const { user } = useAuth()
  const [agent, setAgent] = useState(null)
  const [reviews, setReviews] = useState([])
  const [loading, setLoading] = useState(true)
  const [installing, setInstalling] = useState(false)
  const [error, setError] = useState('')

  const fetchAgent = () => agentAPI.detail(id).then(setAgent).catch(() => setError('Agent not found'))
  const fetchReviews = () => reviewAPI.list(id).then(setReviews).catch(() => {})

  useEffect(() => {
    Promise.all([fetchAgent(), fetchReviews()]).finally(() => setLoading(false))
  }, [id])

  const handleInstall = async () => {
    setInstalling(true)
    try {
      if (agent.is_installed) {
        await agentAPI.uninstall(id)
      } else {
        await agentAPI.install(id)
      }
      await fetchAgent()
    } catch {
      setError('Action failed')
    } finally {
      setInstalling(false)
    }
  }

  const handleReviewSubmit = async (data) => {
    await reviewAPI.create(id, data)
    await Promise.all([fetchAgent(), fetchReviews()])
  }

  const handleReviewDelete = async (reviewId) => {
    await reviewAPI.delete(id, reviewId)
    await Promise.all([fetchAgent(), fetchReviews()])
  }

  if (loading) return <Container className="py-4"><p>Loading...</p></Container>
  if (!agent) return <Container className="py-4"><Alert variant="danger">{error || 'Not found'}</Alert></Container>

  return (
    <Container className="py-4">
      <Row>
        <Col lg={8}>
          <div className="d-flex align-items-start mb-4">
            {agent.icon_url ? (
              <img src={agent.icon_url} alt={agent.name} className="agent-icon me-3" style={{ width: 80, height: 80 }} />
            ) : (
              <div className="agent-icon-placeholder me-3" style={{ width: 80, height: 80, fontSize: 32 }}>
                {agent.name.charAt(0)}
              </div>
            )}
            <div>
              <h1 className="mb-1">{agent.name}</h1>
              <p className="text-muted mb-2">by {agent.creator?.username}</p>
              <div className="d-flex align-items-center gap-2 mb-2">
                <StarRating value={Math.round(agent.avg_rating)} readonly />
                <span className="text-muted">({agent.review_count} reviews)</span>
                <PricingBadge type={agent.pricing_type} price={agent.price_amount} />
              </div>
              <p className="text-muted">{agent.tagline}</p>
            </div>
          </div>

          <AgentScreenshots urls={agent.screenshot_urls} />

          <Card className="mb-4">
            <Card.Body>
              <h4>About</h4>
              <p>{agent.description || 'No description provided.'}</p>
            </Card.Body>
          </Card>

          <h4 className="mb-3">Reviews ({reviews.length})</h4>
          {user && (
            <Card className="mb-4">
              <Card.Body>
                <h5>Write a Review</h5>
                <ReviewForm onSubmit={handleReviewSubmit} />
              </Card.Body>
            </Card>
          )}
          {reviews.map((r) => (
            <ReviewCard
              key={r.id}
              review={r}
              currentUserId={user?.id}
              onDelete={handleReviewDelete}
            />
          ))}
          {reviews.length === 0 && <p className="text-muted">No reviews yet.</p>}
        </Col>

        <Col lg={4}>
          <Card className="mb-4">
            <Card.Body>
              {user ? (
                <Button
                  variant={agent.is_installed ? 'outline-danger' : 'primary'}
                  className="w-100 mb-3"
                  onClick={handleInstall}
                  disabled={installing}
                >
                  {installing ? '...' : agent.is_installed ? 'Uninstall' : 'Install'}
                </Button>
              ) : (
                <Button as={Link} to="/login" variant="primary" className="w-100 mb-3">
                  Login to Install
                </Button>
              )}
              <div className="mb-2"><strong>Type:</strong> {agent.agent_type}</div>
              <div className="mb-2"><strong>Platform:</strong> {agent.platform}</div>
              <div className="mb-2"><strong>Version:</strong> {agent.version}</div>
              <div className="mb-2"><strong>Installs:</strong> {agent.install_count}</div>
              {agent.category && (
                <div className="mb-2"><strong>Category:</strong> {agent.category.name}</div>
              )}
              {agent.website_url && (
                <div className="mb-2">
                  <a href={agent.website_url} target="_blank" rel="noopener noreferrer">
                    Website
                  </a>
                </div>
              )}
              {agent.tags?.length > 0 && (
                <div className="mt-3">
                  {agent.tags.map((t) => (
                    <Badge key={t.id} bg="secondary" className="me-1">{t.name}</Badge>
                  ))}
                </div>
              )}
            </Card.Body>
          </Card>

          {user && user.id === agent.creator?.id && (
            <Button as={Link} to={`/agents/${agent.id}/edit`} variant="outline-primary" className="w-100">
              Edit Agent
            </Button>
          )}
        </Col>
      </Row>
    </Container>
  )
}
