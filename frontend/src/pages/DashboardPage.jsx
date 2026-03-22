import { useState, useEffect } from 'react'
import { Container, Tabs, Tab, Row, Col, Button, Alert } from 'react-bootstrap'
import { Link } from 'react-router-dom'
import { agentAPI } from '../api'
import AgentCard from '../components/AgentCard'

export default function DashboardPage() {
  const [myAgents, setMyAgents] = useState([])
  const [installedAgents, setInstalledAgents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    Promise.all([
      agentAPI.mine().then(setMyAgents).catch(() => setMyAgents([])),
      agentAPI.installed().then(setInstalledAgents).catch(() => setInstalledAgents([])),
    ]).finally(() => setLoading(false))
  }, [])

  if (loading) return <Container className="py-4"><p>Loading...</p></Container>

  return (
    <Container className="py-4">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h1>Dashboard</h1>
        <Button as={Link} to="/agents/new">List New Agent</Button>
      </div>

      {error && <Alert variant="danger">{error}</Alert>}

      <Tabs defaultActiveKey="my-agents" className="mb-4">
        <Tab eventKey="my-agents" title={`My Agents (${myAgents.length})`}>
          <Row className="g-4">
            {myAgents.map((agent) => (
              <Col key={agent.id} xs={12} md={6} lg={4}>
                <AgentCard agent={agent} />
              </Col>
            ))}
          </Row>
          {myAgents.length === 0 && (
            <p className="text-center text-muted mt-4">
              You haven't listed any agents yet.{' '}
              <Link to="/agents/new">Create one now</Link>
            </p>
          )}
        </Tab>
        <Tab eventKey="installed" title={`Installed (${installedAgents.length})`}>
          <Row className="g-4">
            {installedAgents.map((agent) => (
              <Col key={agent.id} xs={12} md={6} lg={4}>
                <AgentCard agent={agent} />
              </Col>
            ))}
          </Row>
          {installedAgents.length === 0 && (
            <p className="text-center text-muted mt-4">
              You haven't installed any agents yet.{' '}
              <Link to="/marketplace">Browse the marketplace</Link>
            </p>
          )}
        </Tab>
      </Tabs>
    </Container>
  )
}
