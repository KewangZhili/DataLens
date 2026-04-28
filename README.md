# DataLens

A single-JAR app to explore any database — browse schemas, run queries, inspect tables.

```bash
./setup.sh
```

That's it. Opens in your browser at `http://localhost:8085`.

> **Already ran setup once?** Just run `./start.sh`

---

## Connect to a Database

DataLens supports **PostgreSQL, MySQL, MariaDB, SQLite, and H2**.

### SQLite (quickest — no server needed)

A sample database is included. In the app:

1. Click **+ New Connection**
2. Database Type: **SQLite**
3. File Path: `/full/path/to/DataLens/sample.db`
4. Click **Connect**

You'll see tables (`employees`, `departments`, `projects`) and a view (`employee_summary`) ready to query.

### MySQL

```bash
# Start MySQL (if not already running)
docker run -d --name mysql-demo \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=demo \
  -p 3306:3306 mysql:8
```

In the app: Host `localhost`, Port `3306`, Database `demo`, Username `root`, Password `root`.

> No Docker? See [docs/database-setup.md](docs/database-setup.md) for native install instructions.

### PostgreSQL

```bash
docker run -d --name pg-demo \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=demo \
  -p 5432:5432 postgres:16
```

In the app: Host `localhost`, Port `5432`, Database `demo`, Username `postgres`, Password `postgres`.

### MariaDB

```bash
docker run -d --name maria-demo \
  -e MARIADB_ROOT_PASSWORD=root \
  -e MARIADB_DATABASE=demo \
  -p 3307:3306 mariadb:11
```

In the app: Host `localhost`, Port `3307`, Database `demo`, Username `root`, Password `root`.

### H2 (embedded, no server)

In the app: Database Type **H2**, File Path `/tmp/testdb` (creates the file automatically).

---

## What Can You Do

- **Browse** — sidebar shows all schemas, tables, and views in a tree
- **Inspect** — click a table to see columns, types, indexes, foreign keys, primary keys
- **Query** — write SQL, hit Execute (or Cmd+Enter), see results in a data grid
- **Multi-connect** — open several databases at once, switch between tabs

---

## Deeper Reading

| Topic | Link |
|-------|------|
| Database setup without Docker | [docs/database-setup.md](docs/database-setup.md) |
| Architecture & design | [docs/architecture.md](docs/architecture.md) |
| API reference | [docs/api.md](docs/api.md) |
| Deployment (free hosting) | [docs/deployment.md](docs/deployment.md) |
| Project structure | [docs/project-structure.md](docs/project-structure.md) |
| Demo & presentation | [demo/DEMO.md](demo/DEMO.md) |

---

## Tech Stack

Java 21, Spring Boot 3.3, React 18, Vite 6, HikariCP, JDBC — all open source, no API keys, no accounts.

Full license breakdown in [docs/architecture.md](docs/architecture.md#tech-stack).
