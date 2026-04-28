#!/bin/bash
set -e

# ============================================================
#  DataLens — One-Click Setup
#  Works on a completely fresh macOS or Linux machine.
#  Installs Java 21+ if missing, builds a single JAR
#  (frontend + backend), creates a sample DB, and launches.
# ============================================================

DIR="$(cd "$(dirname "$0")" && pwd)"
JAVA_MIN=21
PORT=8085
JAR="$DIR/backend/target/datalens.jar"

# ---------- Colors ----------
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

info()  { echo -e "${CYAN}[DataLens]${NC} $1"; }
ok()    { echo -e "${GREEN}[  OK  ]${NC} $1"; }
warn()  { echo -e "${YELLOW}[ WARN ]${NC} $1"; }
fail()  { echo -e "${RED}[FAILED]${NC} $1"; exit 1; }

echo ""
echo -e "${BOLD}╔══════════════════════════════════════╗${NC}"
echo -e "${BOLD}║     DataLens — Database Explorer      ║${NC}"
echo -e "${BOLD}║        One-Click Setup                ║${NC}"
echo -e "${BOLD}╚══════════════════════════════════════╝${NC}"
echo ""

# ---------- Helper: find real Java binary ----------
# Some systems have wrapper scripts at /usr/local/bin/java that
# don't actually run Java. This function finds the real JDK.
find_real_java() {
    # 1. macOS: use java_home utility (most reliable)
    if [ -x /usr/libexec/java_home ]; then
        local JH
        JH=$(/usr/libexec/java_home 2>/dev/null) && [ -x "$JH/bin/java" ] && {
            echo "$JH"
            return 0
        }
    fi
    # 2. Check JAVA_HOME if set
    if [ -n "$JAVA_HOME" ] && [ -x "$JAVA_HOME/bin/java" ]; then
        echo "$JAVA_HOME"
        return 0
    fi
    # 3. Scan known JDK install locations
    local dirs=(
        /Library/Java/JavaVirtualMachines/*/Contents/Home
        /usr/lib/jvm/java-*
        /usr/lib/jvm/temurin-*
        /opt/homebrew/opt/openjdk*/libexec/openjdk.jdk/Contents/Home
    )
    for d in "${dirs[@]}"; do
        [ -x "$d/bin/java" ] && { echo "$d"; return 0; }
    done
    # 4. Fall back to whatever 'java' is on PATH (might be a real binary)
    if command -v java &>/dev/null; then
        local ver
        ver=$(java -version 2>&1 | head -1)
        if echo "$ver" | grep -qE 'version "[0-9]'; then
            echo ""  # no JAVA_HOME but java works
            return 0
        fi
    fi
    return 1
}

set_java_env() {
    local JH
    JH=$(find_real_java) || return 1
    if [ -n "$JH" ]; then
        export JAVA_HOME="$JH"
        export PATH="$JAVA_HOME/bin:$PATH"
    fi
    # Verify it actually works
    java -version 2>&1 | head -1 | grep -qE 'version "[0-9]' || return 1
    return 0
}

get_java_major() {
    java -version 2>&1 | head -1 | sed -E 's/.*"([0-9]+).*/\1/'
}

# ---------- Step 1: Ensure Java 21+ ----------
info "Checking Java..."

install_java() {
    local OS="$(uname -s)"
    case "$OS" in
        Darwin)
            if command -v brew &>/dev/null; then
                info "Installing Java 21 via Homebrew..."
                brew install --cask temurin@21
            else
                info "Installing Homebrew first..."
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
                eval "$(/opt/homebrew/bin/brew shellenv 2>/dev/null || /usr/local/bin/brew shellenv 2>/dev/null)"
                brew install --cask temurin@21
            fi
            ;;
        Linux)
            if command -v apt-get &>/dev/null; then
                info "Installing Java 21 via apt..."
                sudo apt-get update -qq
                sudo apt-get install -y -qq openjdk-21-jdk
            elif command -v dnf &>/dev/null; then
                info "Installing Java 21 via dnf..."
                sudo dnf install -y java-21-openjdk-devel
            elif command -v yum &>/dev/null; then
                info "Installing Java 21 via yum..."
                sudo yum install -y java-21-openjdk-devel
            elif command -v pacman &>/dev/null; then
                info "Installing Java 21 via pacman..."
                sudo pacman -S --noconfirm jdk21-openjdk
            else
                fail "Could not detect package manager. Please install Java 21+ manually."
            fi
            ;;
        *)
            fail "Unsupported OS: $OS. Please install Java 21+ manually."
            ;;
    esac
}

if set_java_env; then
    JAVA_VER=$(get_java_major)
    if [ "$JAVA_VER" -ge "$JAVA_MIN" ] 2>/dev/null; then
        ok "Java $JAVA_VER found (${JAVA_HOME:-system})"
    else
        warn "Java $JAVA_VER found but need $JAVA_MIN+. Installing..."
        install_java
        set_java_env || fail "Java installation failed."
        ok "Java $(get_java_major) installed"
    fi
else
    warn "Java not found. Installing..."
    install_java
    set_java_env || fail "Java installation failed. Please install Java 21+ manually."
    ok "Java $(get_java_major) installed"
fi

# ---------- Step 2: Create sample database ----------
info "Creating sample database..."

SAMPLE_DB="$DIR/sample.db"
if command -v sqlite3 &>/dev/null; then
    sqlite3 "$SAMPLE_DB" <<'SQL'
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL,
    hire_date TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS departments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    budget REAL DEFAULT 0,
    manager_id INTEGER REFERENCES employees(id)
);
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department_id INTEGER REFERENCES departments(id),
    status TEXT DEFAULT 'active',
    start_date TEXT,
    end_date TEXT
);
CREATE INDEX IF NOT EXISTS idx_emp_dept ON employees(department);
CREATE INDEX IF NOT EXISTS idx_proj_dept ON projects(department_id);
INSERT OR IGNORE INTO employees (name, email, department, salary, hire_date) VALUES
  ('Alice Johnson', 'alice@example.com', 'Engineering', 125000, '2021-03-15'),
  ('Bob Smith', 'bob@example.com', 'Engineering', 115000, '2020-07-01'),
  ('Carol Williams', 'carol@example.com', 'Design', 95000, '2022-01-10'),
  ('David Brown', 'david@example.com', 'Marketing', 88000, '2021-09-22'),
  ('Eva Martinez', 'eva@example.com', 'Engineering', 130000, '2019-11-05'),
  ('Frank Lee', 'frank@example.com', 'Sales', 92000, '2023-02-14'),
  ('Grace Kim', 'grace@example.com', 'Design', 98000, '2022-06-30'),
  ('Henry Chen', 'henry@example.com', 'Marketing', 85000, '2023-08-01');
INSERT OR IGNORE INTO departments (name, budget, manager_id) VALUES
  ('Engineering', 500000, 5), ('Design', 200000, 3),
  ('Marketing', 150000, 4), ('Sales', 180000, 6);
INSERT OR IGNORE INTO projects (name, department_id, status, start_date, end_date) VALUES
  ('DataLens v2', 1, 'active', '2024-01-01', NULL),
  ('Brand Refresh', 2, 'active', '2024-03-01', NULL),
  ('Q4 Campaign', 3, 'completed', '2023-10-01', '2023-12-31'),
  ('API Gateway', 1, 'active', '2024-02-15', NULL),
  ('Sales Portal', 4, 'planning', '2024-06-01', NULL);
CREATE VIEW IF NOT EXISTS employee_summary AS
  SELECT e.name, e.department, e.salary, d.budget as dept_budget
  FROM employees e JOIN departments d ON e.department = d.name;
SQL
    ok "Sample database created at $SAMPLE_DB"
else
    warn "sqlite3 not found — skipping sample DB (you can still connect to any database)"
fi

# ---------- Step 3: Build the single JAR ----------
info "Building DataLens (first run downloads dependencies — may take 2-3 minutes)..."

cd "$DIR/backend"
chmod +x mvnw 2>/dev/null

BUILD_LOG="/tmp/datalens-build.log"

# Force npm to use the public registry regardless of any user/global ~/.npmrc.
# Without this, contributors whose machines are configured to use a private
# mirror can either (a) fail when that mirror isn't reachable, or
# (b) regenerate a package-lock.json with private URLs that breaks every
# external clone.
NPM_USERCONFIG="$(mktemp -t datalens-npmrc.XXXXXX 2>/dev/null || mktemp)"
printf 'registry=https://registry.npmjs.org/\naudit=false\nfund=false\n' > "$NPM_USERCONFIG"
export NPM_CONFIG_USERCONFIG="$NPM_USERCONFIG"
trap 'rm -f "$NPM_USERCONFIG"' EXIT

# Run the build — show progress, capture full log. We surface npm error/warn
# lines so dependency-install failures aren't silently filtered out.
set +e
./mvnw clean package -s settings-local.xml -DskipTests 2>&1 \
    | tee "$BUILD_LOG" \
    | grep -E "^\[INFO\] ---|^\[INFO\] BUILD|^\[ERROR\]|^npm (ERR|WARN|warn|error|notice)|Running|Downloading|Downloaded"
MVN_STATUS=${PIPESTATUS[0]}
set -e

if [ "$MVN_STATUS" -ne 0 ] || [ ! -f "$JAR" ]; then
    echo ""
    echo -e "${RED}─────────────────────────────────────────────${NC}"
    echo -e "${RED}Build failed (mvn exit $MVN_STATUS). Last 60 lines of log:${NC}"
    echo -e "${RED}─────────────────────────────────────────────${NC}"
    tail -60 "$BUILD_LOG"
    echo ""
    echo -e "${YELLOW}Full log: $BUILD_LOG${NC}"
    if grep -qE 'ENOTFOUND|getaddrinfo ENOTFOUND|ECONNREFUSED|EAI_AGAIN' "$BUILD_LOG" 2>/dev/null; then
        echo ""
        warn "Detected an unreachable npm registry hostname during install."
        warn "If frontend/package-lock.json was generated on a machine with a"
        warn "private npm mirror, regenerate it against the public registry:"
        warn "  cd frontend && rm -rf node_modules package-lock.json"
        warn "  npm install --registry=https://registry.npmjs.org/"
    fi
    fail "Build failed. See errors above."
fi

ok "Built successfully: datalens.jar ($(du -h "$JAR" | awk '{print $1}'))"

# ---------- Step 4: Launch ----------
echo ""
echo -e "${BOLD}╔══════════════════════════════════════╗${NC}"
echo -e "${BOLD}║         Starting DataLens...          ║${NC}"
echo -e "${BOLD}╚══════════════════════════════════════╝${NC}"
echo ""

cd "$DIR"
java -jar "$JAR" --server.port=$PORT &
APP_PID=$!

# Wait for app to be ready
for i in $(seq 1 60); do
    if curl -s "http://localhost:$PORT/api/connections" > /dev/null 2>&1; then
        break
    fi
    sleep 0.5
done

echo ""
echo -e "${GREEN}${BOLD}════════════════════════════════════════════════${NC}"
echo ""
echo -e "${GREEN}${BOLD}   DataLens is running!${NC}"
echo ""
echo -e "   Open:  ${BOLD}http://localhost:${PORT}${NC}"
echo ""
echo -e "   Sample DB: ${CYAN}${SAMPLE_DB}${NC}"
echo -e "   (connect as SQLite, use file path above)"
echo ""
echo -e "   Press ${BOLD}Ctrl+C${NC} to stop."
echo ""
echo -e "${GREEN}${BOLD}════════════════════════════════════════════════${NC}"
echo ""

# Try to open browser
if command -v open &>/dev/null; then
    open "http://localhost:$PORT"
elif command -v xdg-open &>/dev/null; then
    xdg-open "http://localhost:$PORT"
fi

trap "kill $APP_PID 2>/dev/null; echo ''; info 'DataLens stopped.'; exit 0" INT TERM
wait
