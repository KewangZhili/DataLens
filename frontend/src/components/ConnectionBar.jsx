import { useApp } from '../context/AppContext'
import { api } from '../api/client'

export default function ConnectionBar({ onNewConnection }) {
  const { state, dispatch } = useApp()
  const { connections, activeConnection } = state

  async function handleSwitch(id) {
    const conn = connections.find(c => c.id === id)
    if (!conn) return
    dispatch({ type: 'SET_ACTIVE', payload: conn })
    try {
      const schema = await api.getSchema(id)
      dispatch({ type: 'SET_SCHEMA', payload: schema })
    } catch (err) {
      dispatch({ type: 'SET_ERROR', payload: err.message })
    }
  }

  async function handleDisconnect(id) {
    try {
      await api.disconnect(id)
      const all = await api.listConnections()
      dispatch({ type: 'SET_CONNECTIONS', payload: all })
      if (activeConnection?.id === id) {
        dispatch({ type: 'SET_ACTIVE', payload: null })
      }
    } catch (err) {
      dispatch({ type: 'SET_ERROR', payload: err.message })
    }
  }

  return (
    <div className="connection-bar">
      <div className="conn-tabs">
        {connections.map(c => (
          <div key={c.id} className={`conn-tab ${activeConnection?.id === c.id ? 'active' : ''}`}>
            <button className="conn-tab-btn" onClick={() => handleSwitch(c.id)}>
              <span className={`status-dot ${c.connected ? 'online' : 'offline'}`} />
              <span className="conn-name">{c.name}</span>
              <span className="conn-type">{c.type}</span>
            </button>
            <button className="conn-close" onClick={() => handleDisconnect(c.id)} title="Disconnect">&times;</button>
          </div>
        ))}
      </div>
      <button className="btn-new-conn" onClick={onNewConnection}>+ New Connection</button>
    </div>
  )
}
