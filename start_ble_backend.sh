#!/bin/bash

# BLE Backend Startup Script
#
# Multi-device sync
# -----------------
# To synchronise two remote devices set SYNC_SERVER_URL before running:
#
#   export SYNC_SERVER_URL=ws://<sync-server-ip>:8765
#   ./start_ble_backend.sh
#
# The sync server must be started first (./start_sync_server.sh).
# Leave SYNC_SERVER_URL unset to run in standalone mode.

echo "========================================"
echo "  BLE Device Control Backend"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "✅ Starting BLE Backend on port 5001..."
echo "   API: http://localhost:5001"
echo "   Frontend: http://localhost:5001"
if [ -n "$SYNC_SERVER_URL" ]; then
echo "   Sync server: $SYNC_SERVER_URL"
else
echo "   Sync server: (standalone – no sync)"
echo "   Tip: set SYNC_SERVER_URL=ws://<host>:8765 to enable device sync"
fi
echo ""
echo "🔍 Searching for BLE devices with 'wear' in name..."
echo ""

python3 backend.py


