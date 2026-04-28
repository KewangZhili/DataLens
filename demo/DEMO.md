# DataLens — Step-by-Step Demo

A complete walkthrough of every feature in DataLens.

---

## Prerequisites

```bash
cd ~/DataLens
./setup.sh          # builds and launches on http://localhost:8085
```

---

## Step 1: Welcome Screen

When you open `http://localhost:8085`, you see the welcome page:

```
╔══════════════════════════════════════════════════════╗
║                                                      ║
║                       ◆                              ║
║              Welcome to DataLens                     ║
║                                                      ║
║   Connect to any database and explore your data      ║
║   in one place.                                      ║
║                                                      ║
║   Supports PostgreSQL, MySQL, MariaDB, SQLite, H2    ║
║                                                      ║
║              [ + New Connection ]                    ║
║                                                      ║
╚══════════════════════════════════════════════════════╝
```

Click **"+ New Connection"** to get started.

---

## Step 2: Connect to a Database

A modal appears. For the included sample database:

```
┌─────────────────────────────────────┐
│          New Connection             │
├─────────────────────────────────────┤
│                                     │
│  Connection Name                    │
│  ┌───────────────────────────────┐  │
│  │ Sample DB                     │  │
│  └───────────────────────────────┘  │
│                                     │
│  Database Type                      │
│  ┌───────────────────────────────┐  │
│  │ SQLite                    ▼   │  │
│  └───────────────────────────────┘  │
│                                     │
│  File Path                          │
│  ┌───────────────────────────────┐  │
│  │ /Users/you/DataLens/sample.db │  │
│  └───────────────────────────────┘  │
│                                     │
│           [Cancel]  [Connect]       │
└─────────────────────────────────────┘
```

For network databases (PostgreSQL, MySQL, MariaDB), you'll see:

```
┌─────────────────────────────────────┐
│  Database Type                      │
│  ┌───────────────────────────────┐  │
│  │ PostgreSQL                ▼   │  │
│  └───────────────────────────────┘  │
│                                     │
│  Host              Port            │
│  ┌──────────────┐  ┌────────────┐  │
│  │ localhost     │  │ 5432       │  │
│  └──────────────┘  └────────────┘  │
│                                     │
│  Database                           │
│  ┌───────────────────────────────┐  │
│  │ mydb                         │  │
│  └───────────────────────────────┘  │
│                                     │
│  Username           Password        │
│  ┌──────────────┐  ┌────────────┐  │
│  │ postgres     │  │ ••••••     │  │
│  └──────────────┘  └────────────┘  │
│                                     │
│           [Cancel]  [Connect]       │
└─────────────────────────────────────┘
```

Click **Connect**. A green status dot appears in the connection tab.

---

## Step 3: Browse the Schema Tree

The left sidebar populates with the database structure:

```
┌──────────────────────────┐
│ ◇ sample.db              │
│   SQLite 3.47.0          │
│──────────────────────────│
│                          │
│ ▶ MAIN                 4 │  ← click to expand
│                          │
│   Tables (3)             │
│     ■ departments        │
│     ■ employees      ◄── │  ← click any table
│     ■ projects           │
│                          │
│   Views (1)              │
│     ◈ employee_summary   │
│                          │
└──────────────────────────┘
```

- Click the **schema name** (MAIN) to expand
- Click any **table** to inspect it
- Tables show a green icon ■, Views show an orange icon ◈

---

## Step 4: Inspect Table Structure

Click **employees** in the sidebar, then click the **"■ Structure"** tab:

```
┌──────────────────────────────────────────────────────────┐
│  main.employees                              [TABLE]     │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  COLUMNS (6)                                             │
│  ┌──────────┬──────────┬──────┬──────────┬─────┐        │
│  │ Name     │ Type     │ Size │ Nullable │ PK  │        │
│  ├──────────┼──────────┼──────┼──────────┼─────┤        │
│  │ 🔑 id   │ INTEGER  │ 0    │ YES      │ YES │        │
│  │ name     │ TEXT     │ 0    │ NO       │     │        │
│  │ email    │ TEXT     │ 0    │ NO       │     │        │
│  │ department│ TEXT    │ 0    │ NO       │     │        │
│  │ salary   │ REAL     │ 0    │ NO       │     │        │
│  │ hire_date│ TEXT     │ 0    │ NO       │     │        │
│  └──────────┴──────────┴──────┴──────────┴─────┘        │
│                                                          │
│  INDEXES (2)                                             │
│  ┌───────────────────────────────┬────────────┬────────┐ │
│  │ Name                         │ Column     │ Unique │ │
│  ├───────────────────────────────┼────────────┼────────┤ │
│  │ idx_emp_dept                  │ department │ NO     │ │
│  │ sqlite_autoindex_employees_1  │ email      │ YES    │ │
│  └───────────────────────────────┴────────────┴────────┘ │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

Shows columns with types, primary keys highlighted, plus all indexes and foreign keys.

---

## Step 5: Run a SQL Query

Click the **"▶ Query"** tab. Type your SQL and press **Ctrl+Enter** (or click Run):

**Query:**
```sql
SELECT e.name, e.department, e.salary, d.budget
FROM employees e
JOIN departments d ON e.department = d.name
ORDER BY e.salary DESC
```

**Result:**
```
┌──────────────────────────────────────────────────────────┐
│  8 rows │ 1ms                                            │
├──────────────────────────────────────────────────────────┤
│  #  │ name            │ department  │ salary    │ budget │
│─────┼─────────────────┼─────────────┼───────────┼────────│
│  1  │ Eva Martinez    │ Engineering │ 130000.0  │ 500000 │
│  2  │ Alice Johnson   │ Engineering │ 125000.0  │ 500000 │
│  3  │ Bob Smith       │ Engineering │ 115000.0  │ 500000 │
│  4  │ Grace Kim       │ Design      │  98000.0  │ 200000 │
│  5  │ Carol Williams  │ Design      │  95000.0  │ 200000 │
│  6  │ Frank Lee       │ Sales       │  92000.0  │ 180000 │
│  7  │ David Brown     │ Marketing   │  88000.0  │ 150000 │
│  8  │ Henry Chen      │ Marketing   │  85000.0  │ 150000 │
└──────────────────────────────────────────────────────────┘
```

---

## Step 6: Aggregation Queries

```sql
SELECT d.name AS department,
       COUNT(e.id) AS headcount,
       ROUND(AVG(e.salary), 0) AS avg_salary,
       d.budget
FROM departments d
LEFT JOIN employees e ON d.name = e.department
GROUP BY d.name
ORDER BY headcount DESC
```

**Result:**
```
┌──────────────────────────────────────────────────────┐
│  4 rows │ 0ms                                        │
├──────────────────────────────────────────────────────┤
│  #  │ department  │ headcount │ avg_salary │ budget  │
│─────┼─────────────┼───────────┼────────────┼─────────│
│  1  │ Engineering │ 3         │ 123333     │ 500000  │
│  2  │ Design      │ 2         │ 96500      │ 200000  │
│  3  │ Marketing   │ 2         │ 86500      │ 150000  │
│  4  │ Sales       │ 1         │ 92000      │ 180000  │
└──────────────────────────────────────────────────────┘
```

---

## Step 7: Query a View

```sql
SELECT * FROM employee_summary
```

**Result:**
```
┌────────────────────────────────────────────────────────┐
│  8 rows │ 0ms                                          │
├────────────────────────────────────────────────────────┤
│  #  │ name            │ department  │ salary  │ budget │
│─────┼─────────────────┼─────────────┼─────────┼────────│
│  1  │ Alice Johnson   │ Engineering │ 125000  │ 500000 │
│  2  │ Bob Smith       │ Engineering │ 115000  │ 500000 │
│  3  │ Carol Williams  │ Design      │  95000  │ 200000 │
│  4  │ David Brown     │ Marketing   │  88000  │ 150000 │
│  5  │ Eva Martinez    │ Engineering │ 130000  │ 500000 │
│  6  │ Frank Lee       │ Sales       │  92000  │ 180000 │
│  7  │ Grace Kim       │ Design      │  98000  │ 200000 │
│  8  │ Henry Chen      │ Marketing   │  85000  │ 150000 │
└────────────────────────────────────────────────────────┘
```

---

## Step 8: Multiple Connections

Click **"+ New Connection"** again to add another database. Each connection gets its own tab:

```
┌─────────────────────────────────────────────────────────┐
│ ◆ DataLens   [● Sample DB sqlite][● Prod pg][+ New]    │
├──────────────┬──────────────────────────────────────────┤
│ Sidebar      │  Switch between connections by clicking  │
│ updates to   │  the tabs. Each has independent schema   │
│ show the     │  tree, query history, and results.       │
│ selected     │                                          │
│ connection's │  Click ✕ on a tab to disconnect.         │
│ schema       │                                          │
└──────────────┴──────────────────────────────────────────┘
```

---

## Step 9: Write Queries (INSERT / UPDATE / DELETE)

DataLens handles write operations too:

```sql
INSERT INTO employees (name, email, department, salary, hire_date)
VALUES ('Jane Doe', 'jane@example.com', 'Engineering', 140000, '2024-06-01')
```

**Result:**
```
┌───────────────────────────┐
│  1 row │ 2ms              │
├───────────────────────────┤
│  affected_rows            │
│─────────────────────────  │
│  1                        │
└───────────────────────────┘
```

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + Enter` | Run query |
| `Cmd + Enter` | Run query (macOS) |

---

## Quick Reference: Connection Types

| Type | File Path | Host/Port | Example |
|------|-----------|-----------|---------|
| SQLite | `/path/to/db.sqlite` | — | Local file database |
| H2 | `/path/to/db` | — | Embedded Java DB |
| PostgreSQL | — | `localhost:5432` | `mydb` |
| MySQL | — | `localhost:3306` | `mydb` |
| MariaDB | — | `localhost:3306` | `mydb` |
