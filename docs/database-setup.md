# Database Setup Guide

How to set up each supported database for use with DataLens. Pick whichever database you want — SQLite and H2 need nothing installed.

---

## SQLite (zero setup)

SQLite is a file-based database. No server, no install. DataLens includes a sample:

```
File Path: /full/path/to/DataLens/sample.db
```

**Create your own SQLite database:**

```bash
sqlite3 mydata.db <<'SQL'
CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT);
INSERT INTO users VALUES (1, 'Alice', 'alice@example.com');
INSERT INTO users VALUES (2, 'Bob', 'bob@example.com');
SQL
```

Then connect with File Path: `/full/path/to/mydata.db`

> Don't have sqlite3 CLI? No problem — just connect with any file path and H2/SQLite will create the file.

---

## H2 (zero setup)

H2 is an embedded Java database. Just provide a file path in the app:

```
File Path: /tmp/myh2db
```

H2 creates the database file automatically. Good for testing — supports standard SQL.

---

## MySQL

### Option A: Docker (recommended)

```bash
docker run -d --name mysql-demo \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=demo \
  -p 3306:3306 \
  mysql:8
```

Connection settings: Host `localhost`, Port `3306`, Database `demo`, Username `root`, Password `root`.

**Load sample data:**

```bash
docker exec -i mysql-demo mysql -uroot -proot demo <<'SQL'
CREATE TABLE employees (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150),
  department VARCHAR(50),
  salary DECIMAL(10,2),
  hire_date DATE
);

INSERT INTO employees (name, email, department, salary, hire_date) VALUES
  ('Alice Johnson', 'alice@company.com', 'Engineering', 120000, '2021-03-15'),
  ('Bob Smith', 'bob@company.com', 'Marketing', 85000, '2020-07-01'),
  ('Carol Williams', 'carol@company.com', 'Engineering', 135000, '2019-11-20'),
  ('Dave Brown', 'dave@company.com', 'Sales', 95000, '2022-01-10'),
  ('Eva Martinez', 'eva@company.com', 'Engineering', 145000, '2018-06-05');

CREATE TABLE departments (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(50) UNIQUE NOT NULL,
  budget DECIMAL(12,2),
  head_count INT DEFAULT 0
);

INSERT INTO departments (name, budget, head_count) VALUES
  ('Engineering', 2000000, 3),
  ('Marketing', 500000, 1),
  ('Sales', 750000, 1);
SQL
```

### Option B: Native install

**macOS:**
```bash
brew install mysql
brew services start mysql
mysql -u root -e "CREATE DATABASE demo;"
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install -y mysql-server
sudo systemctl start mysql
sudo mysql -e "ALTER USER 'root'@'localhost' IDENTIFIED WITH mysql_native_password BY 'root';"
sudo mysql -u root -proot -e "CREATE DATABASE demo;"
```

**Windows:**
Download from https://dev.mysql.com/downloads/installer/ — run the installer, pick "Developer Default". MySQL starts automatically as a Windows service.

Default port: `3306`.

---

## PostgreSQL

### Option A: Docker (recommended)

```bash
docker run -d --name pg-demo \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=demo \
  -p 5432:5432 \
  postgres:16
```

Connection settings: Host `localhost`, Port `5432`, Database `demo`, Username `postgres`, Password `postgres`.

**Load sample data:**

```bash
docker exec -i pg-demo psql -U postgres -d demo <<'SQL'
CREATE TABLE employees (
  id SERIAL PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(150),
  department VARCHAR(50),
  salary NUMERIC(10,2),
  hire_date DATE
);

INSERT INTO employees (name, email, department, salary, hire_date) VALUES
  ('Alice Johnson', 'alice@company.com', 'Engineering', 120000, '2021-03-15'),
  ('Bob Smith', 'bob@company.com', 'Marketing', 85000, '2020-07-01'),
  ('Carol Williams', 'carol@company.com', 'Engineering', 135000, '2019-11-20'),
  ('Dave Brown', 'dave@company.com', 'Sales', 95000, '2022-01-10'),
  ('Eva Martinez', 'eva@company.com', 'Engineering', 145000, '2018-06-05');

CREATE TABLE departments (
  id SERIAL PRIMARY KEY,
  name VARCHAR(50) UNIQUE NOT NULL,
  budget NUMERIC(12,2),
  head_count INT DEFAULT 0
);

INSERT INTO departments (name, budget, head_count) VALUES
  ('Engineering', 2000000, 3),
  ('Marketing', 500000, 1),
  ('Sales', 750000, 1);

CREATE VIEW employee_summary AS
  SELECT e.name, e.salary, d.name AS department, d.budget
  FROM employees e JOIN departments d ON e.department = d.name;
SQL
```

### Option B: Native install

**macOS:**
```bash
brew install postgresql@16
brew services start postgresql@16
createdb demo
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install -y postgresql
sudo systemctl start postgresql
sudo -u postgres createdb demo
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
```

**Windows:**
Download from https://www.postgresql.org/download/windows/ — run the installer. It sets up the server and pgAdmin.

Default port: `5432`.

---

## MariaDB

### Option A: Docker (recommended)

```bash
docker run -d --name maria-demo \
  -e MARIADB_ROOT_PASSWORD=root \
  -e MARIADB_DATABASE=demo \
  -p 3307:3306 \
  mariadb:11
```

Connection settings: Host `localhost`, Port `3307`, Database `demo`, Username `root`, Password `root`.

Note: port `3307` avoids conflict if MySQL is also running on `3306`.

### Option B: Native install

**macOS:**
```bash
brew install mariadb
brew services start mariadb
mariadb -u root -e "CREATE DATABASE demo;"
```

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install -y mariadb-server
sudo systemctl start mariadb
sudo mariadb -e "ALTER USER 'root'@'localhost' IDENTIFIED BY 'root';"
sudo mariadb -u root -proot -e "CREATE DATABASE demo;"
```

Default port: `3306`.

---

## Connecting to an Existing Database

Already have a database running? Just enter its connection details in the app. DataLens doesn't modify your database — it only reads schema metadata and runs the queries you type.

**Finding your connection details:**

| Database | Default Port | Default User |
|----------|-------------|--------------|
| PostgreSQL | 5432 | `postgres` |
| MySQL | 3306 | `root` |
| MariaDB | 3306 | `root` |
| SQLite | — (file path) | — |
| H2 | — (file path) | `sa` (default) |

---

## Cleanup

Remove Docker containers when done:

```bash
docker stop mysql-demo pg-demo maria-demo 2>/dev/null
docker rm mysql-demo pg-demo maria-demo 2>/dev/null
```
