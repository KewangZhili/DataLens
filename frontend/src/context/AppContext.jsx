import { createContext, useContext, useReducer } from 'react'

const AppContext = createContext()

const initialState = {
  connections: [],
  activeConnection: null,
  schema: null,
  selectedTable: null,
  tableDetail: null,
  queryResult: null,
  loading: false,
  error: null,
}

function reducer(state, action) {
  switch (action.type) {
    case 'SET_CONNECTIONS':
      return { ...state, connections: action.payload }
    case 'SET_ACTIVE':
      return { ...state, activeConnection: action.payload, schema: null, selectedTable: null, tableDetail: null, queryResult: null }
    case 'SET_SCHEMA':
      return { ...state, schema: action.payload }
    case 'SET_TABLE_DETAIL':
      return { ...state, tableDetail: action.payload, selectedTable: action.name }
    case 'SET_QUERY_RESULT':
      return { ...state, queryResult: action.payload }
    case 'SET_LOADING':
      return { ...state, loading: action.payload }
    case 'SET_ERROR':
      return { ...state, error: action.payload }
    case 'CLEAR_ERROR':
      return { ...state, error: null }
    default:
      return state
  }
}

export function AppProvider({ children }) {
  const [state, dispatch] = useReducer(reducer, initialState)
  return (
    <AppContext.Provider value={{ state, dispatch }}>
      {children}
    </AppContext.Provider>
  )
}

export function useApp() {
  return useContext(AppContext)
}
