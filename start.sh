#!/bin/bash
# DataLens — Quick Start (requires prior setup.sh run or pre-built JAR)

DIR="$(cd "$(dirname "$0")" && pwd)"
JAR="$DIR/backend/target/datalens.jar"
PORT=8085

if [ ! -f "$JAR" ]; then
    echo "JAR not found. Run ./setup.sh first to build."
    exit 1
fi

echo ""
echo "Starting DataLens on http://localhost:$PORT ..."
echo "Press Ctrl+C to stop."
echo ""

java -jar "$JAR" --server.port=$PORT &
APP_PID=$!

for i in $(seq 1 30); do
    if curl -s "http://localhost:$PORT/api/connections" > /dev/null 2>&1; then break; fi
    sleep 0.5
done

if command -v open &>/dev/null; then
    open "http://localhost:$PORT"
elif command -v xdg-open &>/dev/null; then
    xdg-open "http://localhost:$PORT"
fi

trap "kill $APP_PID 2>/dev/null; exit 0" INT TERM
wait
