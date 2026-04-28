const BASE = '/api'

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...options,
  })
  if (!res.ok) {
    const err = await res.json().catch(() => ({ message: res.statusText }))
    throw new Error(err.message || 'Request failed')
  }
  if (res.status === 204) return null
  return res.json()
}

export const api = {
  connect: (data) => request('/connections', { method: 'POST', body: JSON.stringify(data) }),
  listConnections: () => request('/connections'),
  getConnection: (id) => request(`/connections/${id}`),
  disconnect: (id) => request(`/connections/${id}`, { method: 'DELETE' }),

  getSchema: (connId) => request(`/schema/${connId}`),
  getTable: (connId, schema, table) => request(`/schema/${connId}/tables/${schema}/${table}`),

  executeQuery: (data) => request('/query', { method: 'POST', body: JSON.stringify(data) }),
}
