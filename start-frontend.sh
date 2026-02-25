#!/bin/bash
# Start the Blockchain Frontend Server

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo "========================================"
echo "🌐 Starting Blockchain Frontend Server"
echo "========================================"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Check required packages
echo "Checking dependencies..."

if ! python3 -c "import flask" 2>/dev/null; then
    echo "Installing Flask..."
    pip install flask -q
fi

if ! python3 -c "import web3" 2>/dev/null; then
    echo "Installing web3..."
    pip install web3 -q
fi

# Check if validators are running
echo "Checking blockchain connection..."
if ! curl -s -X POST -H "Content-Type: application/json" \
    --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}' \
    http://127.0.0.1:8545 > /dev/null 2>&1; then
    echo ""
    echo "⚠️  WARNING: Cannot connect to blockchain at http://127.0.0.1:8545"
    echo ""
    echo "Make sure validators are running:"
    echo "  cd $SCRIPT_DIR"
    echo "  ./start-all.sh"
    echo ""
    echo "Continuing anyway (will connect when validators start)..."
    echo ""
fi

# Start the frontend server
echo ""
echo "🚀 Starting frontend server..."
echo ""
python3 blockchain_frontend.py
