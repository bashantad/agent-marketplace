import { useState, useEffect } from 'react'
import { Container, Row, Col, Form } from 'react-bootstrap'
import { useSearchParams } from 'react-router-dom'
import { agentAPI, categoryAPI } from '../api'
import AgentCard from '../components/AgentCard'
import SearchBar from '../components/SearchBar'

export default function MarketplacePage() {
  const [searchParams, setSearchParams] = useSearchParams()
  const [agents, setAgents] = useState([])
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [totalCount, setTotalCount] = useState(0)
  const [nextPage, setNextPage] = useState(null)

  const q = searchParams.get('q') || ''
  const category = searchParams.get('category') || ''
  const agentType = searchParams.get('agent_type') || ''
  const pricing = searchParams.get('pricing') || ''
  const sort = searchParams.get('sort') || 'newest'

  useEffect(() => {
    categoryAPI.list().then(setCategories).catch(() => {})
  }, [])

  useEffect(() => {
    setLoading(true)
    const params = new URLSearchParams()
    if (q) params.set('q', q)
    if (category) params.set('category', category)
    if (agentType) params.set('agent_type', agentType)
    if (pricing) params.set('pricing', pricing)
    if (sort) params.set('sort', sort)

    agentAPI.list(params.toString()).then((data) => {
      setAgents(data.results || [])
      setTotalCount(data.count || 0)
      setNextPage(data.next)
    }).catch(() => {
      setAgents([])
    }).finally(() => setLoading(false))
  }, [q, category, agentType, pricing, sort])

  const updateParam = (key, value) => {
    const params = new URLSearchParams(searchParams)
    if (value) params.set(key, value)
    else params.delete(key)
    setSearchParams(params)
  }

  return (
    <Container className="py-4">
      <h1 className="mb-4">Browse Agents</h1>

      <Row className="mb-4">
        <Col md={6}>
          <SearchBar value={q} onChange={(v) => updateParam('q', v)} />
        </Col>
      </Row>

      <Row className="mb-4 g-2">
        <Col xs="auto">
          <Form.Select
            value={category}
            onChange={(e) => updateParam('category', e.target.value)}
            size="sm"
          >
            <option value="">All Categories</option>
            {categories.map((c) => (
              <option key={c.id} value={c.slug}>{c.name}</option>
            ))}
          </Form.Select>
        </Col>
        <Col xs="auto">
          <Form.Select
            value={agentType}
            onChange={(e) => updateParam('agent_type', e.target.value)}
            size="sm"
          >
            <option value="">All Types</option>
            <option value="chatbot">Chatbot</option>
            <option value="automation">Automation</option>
            <option value="tool">Tool</option>
            <option value="assistant">Assistant</option>
          </Form.Select>
        </Col>
        <Col xs="auto">
          <Form.Select
            value={pricing}
            onChange={(e) => updateParam('pricing', e.target.value)}
            size="sm"
          >
            <option value="">All Pricing</option>
            <option value="free">Free</option>
            <option value="freemium">Freemium</option>
            <option value="paid">Paid</option>
            <option value="subscription">Subscription</option>
          </Form.Select>
        </Col>
        <Col xs="auto">
          <Form.Select
            value={sort}
            onChange={(e) => updateParam('sort', e.target.value)}
            size="sm"
          >
            <option value="newest">Newest</option>
            <option value="popular">Most Popular</option>
            <option value="top_rated">Top Rated</option>
          </Form.Select>
        </Col>
      </Row>

      <p className="text-muted mb-3">{totalCount} agents found</p>

      {loading ? (
        <p>Loading...</p>
      ) : (
        <Row className="g-4">
          {agents.map((agent) => (
            <Col key={agent.id} xs={12} md={6} lg={4}>
              <AgentCard agent={agent} />
            </Col>
          ))}
        </Row>
      )}

      {!loading && agents.length === 0 && (
        <p className="text-center text-muted mt-4">No agents found matching your criteria.</p>
      )}
    </Container>
  )
}
