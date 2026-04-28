#!/bin/bash

# Scent Sync Server
# -----------------
# Runs the WebSocket relay that keeps two remote BLE backends in sync.
# Start this FIRST (on one of the two machines or a VPS), then start
# start_ble_backend.sh on both machines with SYNC_SERVER_URL set.

echo "========================================"
echo "  🔄  Scent Sync Server"
echo "========================================"
echo ""

# Check for virtual environment
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv venv
fi

# Activate
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

# Configurable host / port
SYNC_HOST="${SYNC_HOST:-0.0.0.0}"
SYNC_PORT="${SYNC_PORT:-8765}"

echo ""
echo "✅ Starting sync server on ${SYNC_HOST}:${SYNC_PORT} ..."
echo ""
echo "  Next steps:"
echo "    1. Note this machine's IP address (e.g. run: ifconfig | grep 'inet ')"
echo "    2. On EACH BLE-backend machine run:"
echo "         export SYNC_SERVER_URL=ws://<this-machine-ip>:${SYNC_PORT}"
echo "         ./start_ble_backend.sh"
echo ""

export SYNC_HOST SYNC_PORT
python3 sync_server.py
