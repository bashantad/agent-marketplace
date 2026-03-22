import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Container, Form, Button, Card, Alert, Row, Col } from 'react-bootstrap'
import { agentAPI, categoryAPI } from '../api'

export default function AgentFormPage() {
  const { id } = useParams()
  const navigate = useNavigate()
  const isEdit = Boolean(id)

  const [categories, setCategories] = useState([])
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)
  const [form, setForm] = useState({
    name: '',
    tagline: '',
    description: '',
    category_id: '',
    agent_type: 'assistant',
    platform: 'other',
    pricing_type: 'free',
    price_amount: '0',
    icon_url: '',
    website_url: '',
    api_endpoint: '',
    version: '1.0.0',
    is_published: false,
    tag_names: [],
  })
  const [tagInput, setTagInput] = useState('')

  useEffect(() => {
    categoryAPI.list().then(setCategories).catch(() => {})
    if (isEdit) {
      agentAPI.detail(id).then((agent) => {
        setForm({
          name: agent.name,
          tagline: agent.tagline || '',
          description: agent.description || '',
          category_id: agent.category?.id || '',
          agent_type: agent.agent_type,
          platform: agent.platform,
          pricing_type: agent.pricing_type,
          price_amount: String(agent.price_amount || '0'),
          icon_url: agent.icon_url || '',
          website_url: agent.website_url || '',
          api_endpoint: agent.api_endpoint || '',
          version: agent.version || '1.0.0',
          is_published: agent.is_published,
          tag_names: agent.tags?.map((t) => t.name) || [],
        })
        setTagInput(agent.tags?.map((t) => t.name).join(', ') || '')
      }).catch(() => setError('Agent not found'))
    }
  }, [id])

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target
    setForm((prev) => ({ ...prev, [name]: type === 'checkbox' ? checked : value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setSubmitting(true)
    setError('')
    try {
      const data = {
        ...form,
        category_id: form.category_id || null,
        price_amount: parseFloat(form.price_amount) || 0,
        tag_names: tagInput.split(',').map((t) => t.trim()).filter(Boolean),
      }
      let result
      if (isEdit) {
        result = await agentAPI.update(id, data)
      } else {
        result = await agentAPI.create(data)
      }
      navigate(`/agents/${result.id}`)
    } catch (err) {
      const msg = err?.data
        ? Object.values(err.data).flat().join(' ')
        : 'Failed to save agent'
      setError(msg)
    } finally {
      setSubmitting(false)
    }
  }

  return (
    <Container className="py-4" style={{ maxWidth: 800 }}>
      <h1 className="mb-4">{isEdit ? 'Edit Agent' : 'List a New Agent'}</h1>
      {error && <Alert variant="danger">{error}</Alert>}
      <Card>
        <Card.Body>
          <Form onSubmit={handleSubmit}>
            <Form.Group className="mb-3">
              <Form.Label>Name *</Form.Label>
              <Form.Control name="name" value={form.name} onChange={handleChange} required />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Tagline</Form.Label>
              <Form.Control name="tagline" value={form.tagline} onChange={handleChange}
                placeholder="A short pitch for your agent" />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Description</Form.Label>
              <Form.Control as="textarea" rows={5} name="description"
                value={form.description} onChange={handleChange} />
            </Form.Group>

            <Row className="mb-3">
              <Col md={6}>
                <Form.Group>
                  <Form.Label>Category</Form.Label>
                  <Form.Select name="category_id" value={form.category_id} onChange={handleChange}>
                    <option value="">No category</option>
                    {categories.map((c) => (
                      <option key={c.id} value={c.id}>{c.name}</option>
                    ))}
                  </Form.Select>
                </Form.Group>
              </Col>
              <Col md={6}>
                <Form.Group>
                  <Form.Label>Agent Type</Form.Label>
                  <Form.Select name="agent_type" value={form.agent_type} onChange={handleChange}>
                    <option value="chatbot">Chatbot</option>
                    <option value="automation">Automation</option>
                    <option value="tool">Tool</option>
                    <option value="assistant">Assistant</option>
                  </Form.Select>
                </Form.Group>
              </Col>
            </Row>

            <Row className="mb-3">
              <Col md={4}>
                <Form.Group>
                  <Form.Label>Platform</Form.Label>
                  <Form.Select name="platform" value={form.platform} onChange={handleChange}>
                    <option value="openai">OpenAI</option>
                    <option value="anthropic">Anthropic</option>
                    <option value="custom">Custom</option>
                    <option value="other">Other</option>
                  </Form.Select>
                </Form.Group>
              </Col>
              <Col md={4}>
                <Form.Group>
                  <Form.Label>Pricing</Form.Label>
                  <Form.Select name="pricing_type" value={form.pricing_type} onChange={handleChange}>
                    <option value="free">Free</option>
                    <option value="freemium">Freemium</option>
                    <option value="paid">Paid</option>
                    <option value="subscription">Subscription</option>
                  </Form.Select>
                </Form.Group>
              </Col>
              <Col md={4}>
                <Form.Group>
                  <Form.Label>Price ($)</Form.Label>
                  <Form.Control type="number" step="0.01" name="price_amount"
                    value={form.price_amount} onChange={handleChange} />
                </Form.Group>
              </Col>
            </Row>

            <Form.Group className="mb-3">
              <Form.Label>Icon URL</Form.Label>
              <Form.Control name="icon_url" value={form.icon_url} onChange={handleChange}
                placeholder="https://example.com/icon.png" />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Website URL</Form.Label>
              <Form.Control name="website_url" value={form.website_url} onChange={handleChange} />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Tags (comma-separated)</Form.Label>
              <Form.Control value={tagInput} onChange={(e) => setTagInput(e.target.value)}
                placeholder="nlp, chatbot, productivity" />
            </Form.Group>

            <Form.Group className="mb-3">
              <Form.Label>Version</Form.Label>
              <Form.Control name="version" value={form.version} onChange={handleChange} />
            </Form.Group>

            <Form.Check
              type="checkbox"
              label="Publish (visible in marketplace)"
              name="is_published"
              checked={form.is_published}
              onChange={handleChange}
              className="mb-3"
            />

            <Button type="submit" disabled={submitting}>
              {submitting ? 'Saving...' : isEdit ? 'Update Agent' : 'Create Agent'}
            </Button>
          </Form>
        </Card.Body>
      </Card>
    </Container>
  )
}
