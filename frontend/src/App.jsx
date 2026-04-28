import { useState } from 'react'
import { AppProvider, useApp } from './context/AppContext'
import ConnectionBar from './components/ConnectionBar'
import ConnectionModal from './components/ConnectionModal'
import Sidebar from './components/Sidebar'
import QueryEditor from './components/QueryEditor'
import DataGrid from './components/DataGrid'
import TableDetail from './components/TableDetail'
import './App.css'

function Layout() {
  const [showModal, setShowModal] = useState(false)
  const [activeTab, setActiveTab] = useState('query')
  const { state } = useApp()

  return (
    <div className="app">
      <header className="app-header">
        <div className="logo">
          <div className="logo-mark">
            <svg viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
              <circle cx="12" cy="12" r="3" />
              <path d="M12 2v4m0 12v4M2 12h4m12 0h4" />
            </svg>
          </div>
          <span className="logo-text">DataLens</span>
        </div>
        <ConnectionBar onNewConnection={() => setShowModal(true)} />
      </header>

      <div className="app-body">
        <Sidebar />
        <main className="main-panel">
          {state.activeConnection ? (
            <>
              <div className="tab-bar">
                <button className={`tab ${activeTab === 'query' ? 'active' : ''}`} onClick={() => setActiveTab('query')}>
                  Query
                </button>
                <button className={`tab ${activeTab === 'structure' ? 'active' : ''}`} onClick={() => setActiveTab('structure')}>
                  Structure
                </button>
              </div>
              <div className="tab-content">
                {activeTab === 'query' ? (
                  <>
                    <QueryEditor />
                    <DataGrid />
                  </>
                ) : (
                  <TableDetail />
                )}
              </div>
            </>
          ) : (
            <div className="welcome">
              <div className="welcome-icon">
                <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                  <circle cx="12" cy="12" r="3" />
                  <path d="M12 2v4m0 12v4M2 12h4m12 0h4" />
                </svg>
              </div>
              <h1>Welcome to DataLens</h1>
              <p>Connect to any database and explore your data in one place.</p>
              <p className="supported">PostgreSQL &middot; MySQL &middot; MariaDB &middot; SQLite &middot; H2</p>
              <button className="btn-primary btn-large" onClick={() => setShowModal(true)}>
                New Connection
              </button>
            </div>
          )}
        </main>
      </div>

      {state.loading && (
        <div className="global-loader">
          <div className="loader-bar" />
        </div>
      )}

      {showModal && <ConnectionModal onClose={() => setShowModal(false)} />}
    </div>
  )
}

export default function App() {
  return (
    <AppProvider>
      <Layout />
    </AppProvider>
  )
}
