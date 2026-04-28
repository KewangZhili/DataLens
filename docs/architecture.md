# Architecture & Design

## High-Level Design

```
┌──────────────────────────────────────────────────────────────────┐
│                         USER (Browser)                           │
│                    http://localhost:8085                          │
└────────────────────────────┬─────────────────────────────────────┘
                             │ HTTP
                             ▼
┌──────────────────────────────────────────────────────────────────┐
│                    SINGLE JAR (~45MB)                             │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │              Embedded Tomcat (Port 8085)                    │  │
│  ├──────────────────────┬─────────────────────────────────────┤  │
│  │   Static Assets      │         REST API                    │  │
│  │   (React SPA)        │     /api/connections                │  │
│  │                      │     /api/schema                     │  │
│  │   index.html         │     /api/query                      │  │
│  │   /assets/*.js       │                                     │  │
│  │   /assets/*.css      │                                     │  │
│  ├──────────────────────┴─────────────────────────────────────┤  │
│  │                    Service Layer                            │  │
│  │  ┌─────────────────┐ ┌──────────────┐ ┌────────────────┐  │  │
│  │  │Connection Service│ │Schema Service│ │ Query Service   │  │  │
│  │  │  (HikariCP)      │ │ (JDBC Meta)  │ │ (SQL Execute)  │  │  │
│  │  └────────┬─────────┘ └──────┬───────┘ └───────┬────────┘  │  │
│  │  ┌────────┴──────────────────┴──────────────────┴────────┐  │  │
│  │  │              JDBC Connection Pool (HikariCP)           │  │  │
│  │  └────────┬──────────┬──────────┬──────────┬─────────────┘  │  │
│  └───────────┼──────────┼──────────┼──────────┼───────────────┘  │
└──────────────┼──────────┼──────────┼──────────┼──────────────────┘
               ▼          ▼          ▼          ▼
         ┌──────────┐┌──────────┐┌──────────┐┌──────────┐
         │PostgreSQL││  MySQL   ││  SQLite  ││   H2     │
         │          ││  MariaDB ││          ││          │
         └──────────┘└──────────┘└──────────┘└──────────┘
```

## Design Decisions

| Decision | Why |
|----------|-----|
| Single JAR | `java -jar` and done. No reverse proxy, no separate frontend server. |
| JDBC DatabaseMetaData for introspection | Works across all databases without DB-specific SQL. |
| HikariCP connection pooling | Industry standard. Low latency, small footprint. |
| React embedded in JAR | Build once, serve from same origin. No CORS in production. |
| Maven Wrapper | No Maven install on target machine. |
| frontend-maven-plugin | Downloads Node/npm at build time. No Node install needed. |
| No ORM | Direct JDBC gives full control for a metadata-exploration tool. |

## Low-Level Design

### Backend Services

**ConnectionService** — manages the lifecycle of database connections.

```
connect(request) → validate type → build JDBC URL → create HikariDataSource
                 → test connection → store in ConcurrentHashMap → return info

JDBC URL patterns:
  postgresql → jdbc:postgresql://host:port/database
  mysql      → jdbc:mysql://host:port/database?allowPublicKeyRetrieval=true
  mariadb    → jdbc:mariadb://host:port/database
  sqlite     → jdbc:sqlite:/path/to/file.db
  h2         → jdbc:h2:/path/to/file
```

**SchemaService** — reads database structure using JDBC metadata API.

```
getOverview(connectionId) → DatabaseMetaData
  → getSchemas() or getCatalogs()  (DB-dependent)
  → for each: getTables(catalog, schema, "%", {"TABLE","VIEW"})
  → filter system tables (pg_*, sqlite_*, sql_*)
  → return SchemaOverview

getTableInfo(connectionId, schema, table) →
  → getPrimaryKeys()   → Set<String>
  → getColumns()       → List<ColumnMeta>
  → getIndexInfo()     → List<IndexInfo>
  → getImportedKeys()  → List<ForeignKeyInfo>
  → return TableInfo
```

**QueryService** — executes user SQL safely.

```
execute(connectionId, sql, limit) →
  → Statement.setMaxRows(limit)
  → Statement.execute(sql)
  → if result set: map to List<Map<String,Object>>
  → if update: return affected row count
  → measure execution time
  → return QueryResult
```

### Frontend Components

```
App
├── AppContext (useReducer)
├── ConnectionBar (tabs for active connections)
├── ConnectionModal (new connection form)
├── Sidebar (schema tree: schemas → tables → views)
├── Main Panel
│   ├── Query tab
│   │   ├── QueryEditor (SQL textarea + execute)
│   │   └── DataGrid (results table)
│   └── Structure tab
│       └── TableDetail (columns, indexes, FKs)
└── Global loader bar
```

State is managed with React's `useReducer` — no external libraries. The reducer handles: `SET_CONNECTIONS`, `SET_ACTIVE`, `SET_SCHEMA`, `SET_TABLE_DETAIL`, `SET_QUERY_RESULT`, `SET_LOADING`, `SET_ERROR`, `CLEAR_ERROR`.

## Data Flow

### Connect to Database

```
Browser                    API                     Service               Database
  │  POST /api/connections  │                         │                      │
  │────────────────────────>│  connect(request)       │                      │
  │                         │────────────────────────>│  build URL, create   │
  │                         │                         │  HikariDataSource    │
  │                         │                         │─────────────────────>│
  │                         │                         │  test connection OK  │
  │                         │                         │<─────────────────────│
  │  {id, name, connected}  │  ConnectionInfo         │                      │
  │<────────────────────────│<────────────────────────│                      │
  │                         │                         │                      │
  │  GET /api/schema/{id}   │  getOverview(id)        │  DatabaseMetaData    │
  │────────────────────────>│────────────────────────>│─────────────────────>│
  │  schema tree rendered   │  SchemaOverview         │                      │
  │<────────────────────────│<────────────────────────│<─────────────────────│
```

### Run a Query

```
Browser                    API                     Service               Database
  │  POST /api/query        │                         │                      │
  │  {connectionId,sql,lim} │  execute(id,sql,lim)    │  setMaxRows, execute │
  │────────────────────────>│────────────────────────>│─────────────────────>│
  │                         │                         │  ResultSet           │
  │                         │                         │<─────────────────────│
  │  render DataGrid        │  QueryResult            │  map to List<Map>    │
  │<────────────────────────│<────────────────────────│                      │
```

### Browse Table Structure

```
Browser                    API                     Service               Database
  │  GET /schema/{id}/      │                         │                      │
  │   tables/{schema}/{tbl} │  getTableInfo(...)      │  getPrimaryKeys()    │
  │────────────────────────>│────────────────────────>│  getColumns()        │
  │                         │                         │  getIndexInfo()      │
  │                         │                         │  getImportedKeys()   │
  │                         │                         │─────────────────────>│
  │  render TableDetail     │  TableInfo              │                      │
  │<────────────────────────│<────────────────────────│<─────────────────────│
```

## Tech Stack

| Layer | Technology | License |
|-------|-----------|---------|
| Language | Java 21 | GPL v2 + CE |
| Framework | Spring Boot 3.3 | Apache 2.0 |
| Build | Maven + Maven Wrapper | Apache 2.0 |
| Frontend Build | Vite 6 + frontend-maven-plugin | MIT |
| UI | React 18 | MIT |
| Styling | Custom CSS (no library) | — |
| Connection Pool | HikariCP | Apache 2.0 |
| PostgreSQL Driver | postgresql 42.7 | BSD 2-Clause |
| MySQL Driver | mysql-connector-j 9.1 | GPL v2 |
| SQLite Driver | sqlite-jdbc 3.47 | Apache 2.0 |
| H2 Driver | h2 2.3 | EPL 1.0 / MPL 2.0 |
| MariaDB Driver | mariadb-java-client 3.5 | LGPL 2.1 |

100% open source. No paid services. No API keys. No accounts required.
