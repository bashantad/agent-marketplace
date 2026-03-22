import { useState, useEffect } from 'react'
import { Container, Row, Col } from 'react-bootstrap'
import { Link } from 'react-router-dom'
import { agentAPI } from '../api'
import AgentCard from '../components/AgentCard'

export default function InstalledAgentsPage() {
  const [agents, setAgents] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    agentAPI.installed()
      .then(setAgents)
      .catch(() => setAgents([]))
      .finally(() => setLoading(false))
  }, [])

  if (loading) return <Container className="py-4"><p>Loading...</p></Container>

  return (
    <Container className="py-4">
      <h1 className="mb-4">My Installed Agents</h1>

      {agents.length > 0 ? (
        <Row className="g-4">
          {agents.map((agent) => (
            <Col key={agent.id} xs={12} md={6} lg={4}>
              <AgentCard agent={agent} />
            </Col>
          ))}
        </Row>
      ) : (
        <p className="text-center text-muted mt-4">
          You haven't installed any agents yet.{' '}
          <Link to="/marketplace">Browse the marketplace</Link>
        </p>
      )}
    </Container>
  )
}
