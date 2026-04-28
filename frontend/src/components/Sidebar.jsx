import { useState, useEffect } from 'react'
import { api } from '../api/client'
import { useApp } from '../context/AppContext'

export default function Sidebar() {
  const { state, dispatch } = useApp()
  const { schema, activeConnection, selectedTable } = state
  const [expanded, setExpanded] = useState({})

  useEffect(() => {
    if (schema?.schemas) {
      const initial = {}
      schema.schemas.forEach(s => { initial[s.name] = true })
      setExpanded(initial)
    }
  }, [schema])

  async function handleTableClick(schemaName, tableName) {
    dispatch({ type: 'SET_LOADING', payload: true })
    try {
      const detail = await api.getTable(activeConnection.id, schemaName, tableName)
      dispatch({ type: 'SET_TABLE_DETAIL', payload: detail, name: `${schemaName}.${tableName}` })
    } catch (err) {
      dispatch({ type: 'SET_ERROR', payload: err.message })
    } finally {
      dispatch({ type: 'SET_LOADING', payload: false })
    }
  }

  function toggleSchema(name) {
    setExpanded(e => ({ ...e, [name]: !e[name] }))
  }

  if (!schema) {
    return (
      <div className="sidebar">
        <div className="sidebar-empty">
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" style={{opacity: 0.3, marginBottom: 8}}>
            <ellipse cx="12" cy="5" rx="9" ry="3" />
            <path d="M3 5v14c0 1.66 4.03 3 9 3s9-1.34 9-3V5" />
            <path d="M3 12c0 1.66 4.03 3 9 3s9-1.34 9-3" />
          </svg>
          <p>No connection</p>
          <p className="hint">Add a connection to explore</p>
        </div>
      </div>
    )
  }

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <div className="db-badge">
          <div className="db-icon">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <ellipse cx="12" cy="5" rx="9" ry="3" />
              <path d="M3 5v14c0 1.66 4.03 3 9 3s9-1.34 9-3V5" />
              <path d="M3 12c0 1.66 4.03 3 9 3s9-1.34 9-3" />
            </svg>
          </div>
          <div>
            <div className="db-name">{schema.databaseName || 'Database'}</div>
            <div className="db-meta">{schema.databaseProduct} {schema.databaseVersion?.split(' ')[0]}</div>
          </div>
        </div>
      </div>
      <div className="sidebar-tree">
        {schema.schemas.map(s => (
          <div key={s.name}>
            <div className="tree-node schema-node" onClick={() => toggleSchema(s.name)}>
              <span className={`chevron ${expanded[s.name] ? 'open' : ''}`}>
                <svg width="8" height="8" viewBox="0 0 8 8" fill="currentColor"><path d="M2 1l4 3-4 3z"/></svg>
              </span>
              {s.name}
              <span className="count">{s.tables.length + s.views.length}</span>
            </div>
            {expanded[s.name] && (
              <div className="tree-children">
                {s.tables.length > 0 && (
                  <div className="tree-group">
                    <div className="tree-label">Tables</div>
                    {s.tables.map(t => (
                      <div
                        key={t.name}
                        className={`tree-node table-node ${selectedTable === `${s.name}.${t.name}` ? 'active' : ''}`}
                        onClick={() => handleTableClick(s.name, t.name)}
                      >
                        <span className="table-icon" />
                        {t.name}
                      </div>
                    ))}
                  </div>
                )}
                {s.views.length > 0 && (
                  <div className="tree-group">
                    <div className="tree-label">Views</div>
                    {s.views.map(v => (
                      <div
                        key={v.name}
                        className={`tree-node table-node ${selectedTable === `${s.name}.${v.name}` ? 'active' : ''}`}
                        onClick={() => handleTableClick(s.name, v.name)}
                      >
                        <span className="view-icon" />
                        {v.name}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
