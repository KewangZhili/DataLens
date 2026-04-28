import { useApp } from '../context/AppContext'

export default function DataGrid() {
  const { state } = useApp()
  const { queryResult, error } = state

  if (error) {
    return (
      <div className="data-grid">
        <div className="grid-error">
          <span className="error-icon">
            <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor">
              <path d="M8 1a7 7 0 100 14A7 7 0 008 1zm0 10.5a.75.75 0 110-1.5.75.75 0 010 1.5zM8.75 7.25a.75.75 0 01-1.5 0v-3a.75.75 0 011.5 0v3z"/>
            </svg>
          </span>
          <span>{error}</span>
        </div>
      </div>
    )
  }

  if (!queryResult) {
    return (
      <div className="data-grid">
        <div className="grid-empty">
          <div className="empty-icon">
            <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round">
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <path d="M3 9h18M9 3v18" />
            </svg>
          </div>
          <p>Run a query to see results</p>
        </div>
      </div>
    )
  }

  return (
    <div className="data-grid">
      <div className="grid-status">
        <span className="rows-count">{queryResult.rowCount} row{queryResult.rowCount !== 1 ? 's' : ''}</span>
        <span className="divider">&middot;</span>
        <span>{queryResult.executionTimeMs}ms</span>
      </div>
      <div className="grid-scroll">
        <table className="grid-table">
          <thead>
            <tr>
              <th className="row-num">#</th>
              {queryResult.columns.map(col => (
                <th key={col.name}>
                  <div className="col-header">
                    <span className="col-name">{col.name}</span>
                    <span className="col-type">{col.type}</span>
                  </div>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {queryResult.rows.map((row, i) => (
              <tr key={i}>
                <td className="row-num">{i + 1}</td>
                {queryResult.columns.map(col => (
                  <td key={col.name}>
                    {row[col.name] === null ? <span className="null-val">NULL</span> : String(row[col.name])}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
