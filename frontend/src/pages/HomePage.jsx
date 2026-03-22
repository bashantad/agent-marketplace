import { useState, useEffect } from 'react'
import { Container, Row, Col, Card, Button } from 'react-bootstrap'
import { Link } from 'react-router-dom'
import { agentAPI, categoryAPI } from '../api'
import AgentCard from '../components/AgentCard'

export default function HomePage() {
  const [featured, setFeatured] = useState([])
  const [categories, setCategories] = useState([])

  useEffect(() => {
    agentAPI.list('sort=popular&page_size=6').then((data) => {
      setFeatured(data.results || [])
    }).catch(() => {})
    categoryAPI.list().then(setCategories).catch(() => {})
  }, [])

  return (
    <>
      <div className="hero-section text-center">
        <Container>
          <h1 className="display-4 fw-bold mb-3">AI Agent Marketplace</h1>
          <p className="lead mb-4">
            Discover, install, and review the best AI agents for every task
          </p>
          <Button as={Link} to="/marketplace" variant="light" size="lg">
            Browse Agents
          </Button>
        </Container>
      </div>

      <Container className="py-5">
        <h2 className="mb-4">Categories</h2>
        <Row className="g-3 mb-5">
          {categories.map((cat) => (
            <Col key={cat.id} xs={6} md={3}>
              <Card
                as={Link}
                to={`/marketplace?category=${cat.slug}`}
                className="category-card text-decoration-none text-dark h-100"
              >
                <Card.Body className="text-center">
                  <div className="fs-2 mb-2">{cat.icon || '🤖'}</div>
                  <Card.Title className="fs-6">{cat.name}</Card.Title>
                  <small className="text-muted">{cat.agent_count || 0} agents</small>
                </Card.Body>
              </Card>
            </Col>
          ))}
        </Row>

        <h2 className="mb-4">Popular Agents</h2>
        <Row className="g-4">
          {featured.map((agent) => (
            <Col key={agent.id} xs={12} md={6} lg={4}>
              <AgentCard agent={agent} />
            </Col>
          ))}
        </Row>
        {featured.length === 0 && (
          <p className="text-center text-muted">No agents yet. Be the first to list one!</p>
        )}
      </Container>
    </>
  )
}
