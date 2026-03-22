const API_BASE = '/api'

function getHeaders(includeAuth = false) {
  const headers = { 'Content-Type': 'application/json' }
  if (includeAuth) {
    const token = localStorage.getItem('token')
    if (token) headers['Authorization'] = `Token ${token}`
  }
  return headers
}

async function request(path, options = {}) {
  const res = await fetch(`${API_BASE}${path}`, options)
  if (res.status === 204) return null
  const data = await res.json().catch(() => null)
  if (!res.ok) throw { status: res.status, data }
  return data
}

// Auth
export const authAPI = {
  register: (data) =>
    request('/auth/register/', { method: 'POST', headers: getHeaders(), body: JSON.stringify(data) }),
  login: (data) =>
    request('/auth/login/', { method: 'POST', headers: getHeaders(), body: JSON.stringify(data) }),
  logout: () =>
    request('/auth/logout/', { method: 'POST', headers: getHeaders(true) }),
  me: () =>
    request('/auth/me/', { headers: getHeaders(true) }),
}

// Categories
export const categoryAPI = {
  list: () => request('/categories/', { headers: getHeaders() }),
}

// Agents
export const agentAPI = {
  list: (params = '') =>
    request(`/agents/?${params}`, { headers: getHeaders(true) }),
  detail: (id) =>
    request(`/agents/${id}/`, { headers: getHeaders(true) }),
  create: (data) =>
    request('/agents/create/', { method: 'POST', headers: getHeaders(true), body: JSON.stringify(data) }),
  update: (id, data) =>
    request(`/agents/${id}/update/`, { method: 'PUT', headers: getHeaders(true), body: JSON.stringify(data) }),
  delete: (id) =>
    request(`/agents/${id}/delete/`, { method: 'DELETE', headers: getHeaders(true) }),
  mine: () =>
    request('/agents/mine/', { headers: getHeaders(true) }),
  installed: () =>
    request('/agents/installed/', { headers: getHeaders(true) }),
  install: (id) =>
    request(`/agents/${id}/install/`, { method: 'POST', headers: getHeaders(true) }),
  uninstall: (id) =>
    request(`/agents/${id}/uninstall/`, { method: 'POST', headers: getHeaders(true) }),
}

// Reviews
export const reviewAPI = {
  list: (agentId) =>
    request(`/agents/${agentId}/reviews/`, { headers: getHeaders() }),
  create: (agentId, data) =>
    request(`/agents/${agentId}/reviews/create/`, { method: 'POST', headers: getHeaders(true), body: JSON.stringify(data) }),
  delete: (agentId, reviewId) =>
    request(`/agents/${agentId}/reviews/${reviewId}/delete/`, { method: 'DELETE', headers: getHeaders(true) }),
}
