import { useApp } from '../context/AppContext'

export default function TableDetail() {
  const { state } = useApp()
  const { tableDetail } = state

  if (!tableDetail) {
    return (
      <div className="table-detail" style={{display:'flex',alignItems:'center',justifyContent:'center',color:'var(--text-4)'}}>
        <div style={{textAlign:'center'}}>
          <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.2" strokeLinecap="round" style={{opacity:0.3,marginBottom:12}}>
            <rect x="3" y="3" width="18" height="18" rx="2" />
            <path d="M3 9h18M9 3v18" />
          </svg>
          <p style={{fontSize:14,fontWeight:500}}>Select a table to view its structure</p>
        </div>
      </div>
    )
  }

  return (
    <div className="table-detail">
      <div className="detail-header">
        <h3>{tableDetail.schema}<span style={{color:'var(--text-4)',fontWeight:400}}>.</span>{tableDetail.name}</h3>
        <span className="badge">{tableDetail.type}</span>
      </div>
      <div className="detail-sections">
        <div className="detail-section">
          <h4>Columns ({tableDetail.columns.length})</h4>
          <table className="detail-table">
            <thead>
              <tr>
                <th>Name</th>
                <th>Type</th>
                <th>Nullable</th>
                <th>Primary Key</th>
              </tr>
            </thead>
            <tbody>
              {tableDetail.columns.map(c => (
                <tr key={c.name} className={c.primaryKey ? 'pk-row' : ''}>
                  <td className="col-name">
                    {c.primaryKey && (
                      <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" strokeWidth="2.5" strokeLinecap="round" style={{marginRight:6,verticalAlign:-1}}>
                        <path d="M21 2l-2 2m-7.61 7.61a5.5 5.5 0 11-7.778 7.778 5.5 5.5 0 017.777-7.777zm0 0L15.5 7.5m0 0l3 3L22 7l-3-3m-3.5 3.5L19 4" />
                      </svg>
                    )}
                    {c.name}
                  </td>
                  <td className="col-type">{c.type}</td>
                  <td>{c.nullable ? <span style={{color:'var(--text-3)'}}>Yes</span> : <span style={{color:'var(--text-2)',fontWeight:500}}>No</span>}</td>
                  <td>{c.primaryKey ? <span style={{color:'var(--accent)',fontWeight:600}}>Yes</span> : <span style={{color:'var(--text-4)'}}>—</span>}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        {tableDetail.indexes.length > 0 && (
          <div className="detail-section">
            <h4>Indexes ({tableDetail.indexes.length})</h4>
            <table className="detail-table">
              <thead>
                <tr><th>Name</th><th>Column</th><th>Unique</th></tr>
              </thead>
              <tbody>
                {tableDetail.indexes.map((idx, i) => (
                  <tr key={i}>
                    <td style={{fontFamily:'var(--font-mono)',fontSize:12}}>{idx.name}</td>
                    <td>{idx.columnName}</td>
                    <td>{idx.unique ? <span style={{color:'var(--green)',fontWeight:500}}>Yes</span> : <span style={{color:'var(--text-4)'}}>No</span>}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {tableDetail.foreignKeys.length > 0 && (
          <div className="detail-section">
            <h4>Foreign Keys ({tableDetail.foreignKeys.length})</h4>
            <table className="detail-table">
              <thead>
                <tr><th>Name</th><th>Column</th><th>References</th></tr>
              </thead>
              <tbody>
                {tableDetail.foreignKeys.map((fk, i) => (
                  <tr key={i}>
                    <td style={{fontFamily:'var(--font-mono)',fontSize:12}}>{fk.name}</td>
                    <td>{fk.columnName}</td>
                    <td><span style={{color:'var(--accent)'}}>{fk.referencedTable}</span>.{fk.referencedColumn}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  )
}
