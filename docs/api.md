# API Reference

Base URL: `http://localhost:8085/api`

---

## Connections

### Create connection

```
POST /api/connections
```

**Body (network database — MySQL, PostgreSQL, MariaDB):**
```json
{
  "name": "My Postgres",
  "type": "postgresql",
  "host": "localhost",
  "port": 5432,
  "database": "mydb",
  "username": "user",
  "password": "pass"
}
```

**Body (file database — SQLite, H2):**
```json
{
  "name": "Local SQLite",
  "type": "sqlite",
  "filePath": "/path/to/database.db"
}
```

**Response (201):**
```json
{
  "id": "a1b2c3d4",
  "name": "My Postgres",
  "type": "postgresql",
  "connected": true
}
```

Supported types: `postgresql`, `mysql`, `mariadb`, `sqlite`, `h2`

### List connections

```
GET /api/connections
```

**Response:** array of `ConnectionInfo`

### Get connection

```
GET /api/connections/:id
```

### Delete connection

```
DELETE /api/connections/:id
```

Closes the connection pool. Returns `204 No Content`.

---

## Schema

### Get schema overview

```
GET /api/schema/:connectionId
```

**Response:**
```json
{
  "databaseName": "demo",
  "databaseProduct": "PostgreSQL",
  "databaseVersion": "16.1",
  "schemas": [
    {
      "name": "public",
      "tables": [
        { "name": "employees", "type": "TABLE" },
        { "name": "departments", "type": "TABLE" }
      ],
      "views": [
        { "name": "employee_summary", "type": "VIEW" }
      ]
    }
  ]
}
```

### Get table detail

```
GET /api/schema/:connectionId/tables/:schema/:table
```

**Response:**
```json
{
  "name": "employees",
  "schema": "public",
  "type": "TABLE",
  "columns": [
    { "name": "id", "type": "INTEGER", "size": 10, "nullable": false, "primaryKey": true },
    { "name": "name", "type": "VARCHAR", "size": 100, "nullable": false, "primaryKey": false },
    { "name": "salary", "type": "NUMERIC", "size": 10, "nullable": true, "primaryKey": false }
  ],
  "indexes": [
    { "name": "employees_pkey", "columnName": "id", "unique": true }
  ],
  "foreignKeys": [
    { "name": "fk_department", "columnName": "dept_id", "referencedTable": "departments", "referencedColumn": "id" }
  ]
}
```

---

## Query

### Execute SQL

```
POST /api/query
```

**Body:**
```json
{
  "connectionId": "a1b2c3d4",
  "sql": "SELECT * FROM employees WHERE salary > 100000",
  "limit": 50
}
```

**Response:**
```json
{
  "columns": [
    { "name": "id", "type": "INTEGER", "size": 10, "nullable": false, "primaryKey": true },
    { "name": "name", "type": "VARCHAR", "size": 100, "nullable": false, "primaryKey": false }
  ],
  "rows": [
    { "id": 1, "name": "Alice Johnson" },
    { "id": 3, "name": "Carol Williams" }
  ],
  "rowCount": 2,
  "executionTimeMs": 3,
  "sql": "SELECT * FROM employees WHERE salary > 100000"
}
```

---

## Errors

All errors return:

```json
{
  "error": "ERROR_CODE",
  "message": "Human-readable description"
}
```

| Status | When |
|--------|------|
| 400 | Bad request (missing fields, invalid SQL) |
| 404 | Connection ID not found |
| 500 | Database error, connection failure |
