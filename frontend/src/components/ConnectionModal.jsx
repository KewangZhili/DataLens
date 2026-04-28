import { useState } from 'react'
import { api } from '../api/client'
import { useApp } from '../context/AppContext'

const DB_TYPES = [
  { value: 'postgresql', label: 'PostgreSQL', defaultPort: 5432 },
  { value: 'mysql', label: 'MySQL', defaultPort: 3306 },
  { value: 'mariadb', label: 'MariaDB', defaultPort: 3306 },
  { value: 'sqlite', label: 'SQLite', defaultPort: 0 },
  { value: 'h2', label: 'H2', defaultPort: 0 },
]

export default function ConnectionModal({ onClose }) {
  const { dispatch } = useApp()
  const [form, setForm] = useState({
    name: '', type: 'postgresql', host: 'localhost', port: 5432,
    database: '', username: '', password: '', filePath: ''
  })
  const [error, setError] = useState(null)
  const [connecting, setConnecting] = useState(false)

  const isFileDb = form.type === 'sqlite' || form.type === 'h2'

  function handleTypeChange(type) {
    const db = DB_TYPES.find(d => d.value === type)
    setForm(f => ({ ...f, type, port: db?.defaultPort || 0 }))
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setError(null)
    setConnecting(true)
    try {
      const conn = await api.connect(form)
      const all = await api.listConnections()
      dispatch({ type: 'SET_CONNECTIONS', payload: all })
      dispatch({ type: 'SET_ACTIVE', payload: conn })
      const schema = await api.getSchema(conn.id)
      dispatch({ type: 'SET_SCHEMA', payload: schema })
      onClose()
    } catch (err) {
      setError(err.message)
    } finally {
      setConnecting(false)
    }
  }

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal" onClick={e => e.stopPropagation()}>
        <div className="modal-header">
          <h2>New Connection</h2>
          <button className="btn-icon" onClick={onClose}>&times;</button>
        </div>
        <form onSubmit={handleSubmit}>
          <div className="form-row">
            <label>Connection Name</label>
            <input required value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} placeholder="My Database" />
          </div>
          <div className="form-row">
            <label>Database Type</label>
            <select value={form.type} onChange={e => handleTypeChange(e.target.value)}>
              {DB_TYPES.map(d => <option key={d.value} value={d.value}>{d.label}</option>)}
            </select>
          </div>
          {isFileDb ? (
            <div className="form-row">
              <label>File Path</label>
              <input required value={form.filePath} onChange={e => setForm(f => ({ ...f, filePath: e.target.value }))} placeholder="/path/to/database.db" />
            </div>
          ) : (
            <>
              <div className="form-row-pair">
                <div className="form-row">
                  <label>Host</label>
                  <input required value={form.host} onChange={e => setForm(f => ({ ...f, host: e.target.value }))} />
                </div>
                <div className="form-row" style={{ maxWidth: 100 }}>
                  <label>Port</label>
                  <input required type="number" value={form.port} onChange={e => setForm(f => ({ ...f, port: parseInt(e.target.value) }))} />
                </div>
              </div>
              <div className="form-row">
                <label>Database</label>
                <input required value={form.database} onChange={e => setForm(f => ({ ...f, database: e.target.value }))} />
              </div>
              <div className="form-row-pair">
                <div className="form-row">
                  <label>Username</label>
                  <input value={form.username} onChange={e => setForm(f => ({ ...f, username: e.target.value }))} />
                </div>
                <div className="form-row">
                  <label>Password</label>
                  <input type="password" value={form.password} onChange={e => setForm(f => ({ ...f, password: e.target.value }))} />
                </div>
              </div>
            </>
          )}
          {error && <div className="form-error">{error}</div>}
          <div className="form-actions">
            <button type="button" className="btn-secondary" onClick={onClose}>Cancel</button>
            <button type="submit" className="btn-primary" disabled={connecting}>
              {connecting ? 'Connecting...' : 'Connect'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
