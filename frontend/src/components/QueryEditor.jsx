import { useState } from 'react'
import { api } from '../api/client'
import { useApp } from '../context/AppContext'

export default function QueryEditor() {
  const { state, dispatch } = useApp()
  const { activeConnection } = state
  const [sql, setSql] = useState('SELECT * FROM employees ORDER BY salary DESC;')
  const [limit, setLimit] = useState(100)
  const [running, setRunning] = useState(false)

  async function handleRun() {
    if (!activeConnection) return
    setRunning(true)
    dispatch({ type: 'CLEAR_ERROR' })
    try {
      const result = await api.executeQuery({
        connectionId: activeConnection.id,
        sql,
        limit,
      })
      dispatch({ type: 'SET_QUERY_RESULT', payload: result })
    } catch (err) {
      dispatch({ type: 'SET_ERROR', payload: err.message })
    } finally {
      setRunning(false)
    }
  }

  function handleKeyDown(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault()
      handleRun()
    }
    if (e.key === 'Tab') {
      e.preventDefault()
      const start = e.target.selectionStart
      const end = e.target.selectionEnd
      const val = e.target.value
      setSql(val.substring(0, start) + '  ' + val.substring(end))
      requestAnimationFrame(() => {
        e.target.selectionStart = e.target.selectionEnd = start + 2
      })
    }
  }

  return (
    <div className="query-editor">
      <div className="editor-toolbar">
        <span className="toolbar-label">SQL Query</span>
        <div className="toolbar-actions">
          <label className="limit-label">
            Rows
            <input type="number" className="limit-input" value={limit} onChange={e => setLimit(parseInt(e.target.value) || 100)} min={1} max={10000} />
          </label>
          <button className="btn-run" onClick={handleRun} disabled={running || !activeConnection}>
            {running ? (
              <span className="spinner" />
            ) : (
              <svg width="10" height="12" viewBox="0 0 10 12" fill="currentColor"><path d="M0 0l10 6-10 6z"/></svg>
            )}
            {running ? 'Running...' : 'Execute'}
          </button>
        </div>
      </div>
      <textarea
        className="sql-input"
        value={sql}
        onChange={e => setSql(e.target.value)}
        onKeyDown={handleKeyDown}
        placeholder="Write your SQL here..."
        spellCheck={false}
      />
      <div className="editor-hint">
        <kbd style={{padding:'1px 5px',background:'rgba(255,255,255,0.06)',borderRadius:3,fontSize:10,fontFamily:'var(--font)'}}>
          {navigator.platform?.includes('Mac') ? '⌘' : 'Ctrl'}
        </kbd>
        {' + '}
        <kbd style={{padding:'1px 5px',background:'rgba(255,255,255,0.06)',borderRadius:3,fontSize:10,fontFamily:'var(--font)'}}>Enter</kbd>
        {' to execute'}
      </div>
    </div>
  )
}
