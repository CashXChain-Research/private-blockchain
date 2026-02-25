#!/bin/bash
# Master Startup Script for Private Blockchain (macOS/Linux)
# SECURITY: Starts Beacon Client with JWT auth, then validators with JWT verification

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "===================================================="
echo "Private Ethereum PoA Blockchain - Geth 1.17+ Setup"
echo "===================================================="
echo "SECURITY: JWT Authentication Enabled"
echo ""

# Check dependencies
command -v python3 >/dev/null 2>&1 || { echo "ERROR: Python 3 not found"; exit 1; }
command -v geth >/dev/null 2>&1 || { echo "ERROR: Geth not found"; exit 1; }

# Check if tmux is available
if command -v tmux >/dev/null 2>&1; then
    echo "[*] Using tmux for secure terminal management..."
    
    # Create new tmux session
    tmux new-session -d -s blockchain
    
    # Start Beacon Client FIRST (generates JWT secret)
    echo "[1/3] Starting Beacon Client (port 3500)..."
    echo "      SECURITY: Generating JWT authentication secret"
    tmux new-window -t blockchain -n beacon -c "$SCRIPT_DIR"
    tmux send-keys -t blockchain:beacon "python3 beacon_client.py" Enter
    sleep 3
    
    # Verify JWT secret was created
    if [ ! -f "jwt-secret.txt" ]; then
        echo "ERROR: JWT secret was not created by beacon client"
        echo "Please check beacon client output above"
        exit 1
    fi
    echo "      ✓ JWT secret verified"
    
    # Start Validator 1 with secure script
    echo "[2/3] Starting Validator 1 (port 8545, P2P: 30303)..."
    echo "      SECURITY: Using JWT authentication"
    tmux new-window -t blockchain -n validator1 -c "$SCRIPT_DIR/validator1"
    tmux send-keys -t blockchain:validator1 "bash start-validator-1.17.sh" Enter
    sleep 3
    
    # Start Validator 2 with secure script
    echo "[3/3] Starting Validator 2 (port 8547, P2P: 30304)..."
    echo "      SECURITY: Using JWT authentication"
    tmux new-window -t blockchain -n validator2 -c "$SCRIPT_DIR/validator2"
    tmux send-keys -t blockchain:validator2 "bash start-validator-1.17.sh" Enter
    sleep 3
    
    echo ""
    echo "===================================================="
    echo "All services started in tmux session!"
    echo "SECURITY: All communications JWT authenticated"
    echo ""
    echo "Beacon Client:  http://127.0.0.1:3500 (Requires JWT)"
    echo "Validator 1:    http://127.0.0.1:8545"
    echo "Validator 2:    http://127.0.0.1:8547"
    echo ""
    echo "Tmux commands:"
    echo "  tmux attach -t blockchain         # Attach to session"
    echo "  tmux list-windows -t blockchain   # List windows"
    echo "  tmux kill-session -t blockchain   # Stop all"
    echo ""
    
    sleep 5
    
    # Setup peers
    echo "[*] Connecting validators..."
    python3 setup_peers.py
    
    echo ""
    echo "===================================================="
    echo "Setup complete!"
    echo "SECURITY STATUS:"
    echo "  - JWT authentication: ENABLED"
    echo "  - CORS: localhost only"
    echo "  - Network: Private (127.0.0.1 only)"
    echo "===================================================="
    echo ""
    echo "To view logs:"
    echo "  tmux attach -t blockchain"
    echo ""
    
else
    # Fallback: Instructions for manual startup
    echo "⚠️  ERROR: tmux not found. Installing tmux is recommended for security."
    echo ""
    echo "To install tmux:"
    echo "  macOS:  brew install tmux"
    echo "  Linux:  sudo apt-get install tmux"
    echo ""
    echo "Or run validators manually:"
    echo ""
    echo "Terminal 1 - Beacon Client (generates JWT secret):"
    echo "  cd $SCRIPT_DIR"
    echo "  python3 beacon_client.py"
    echo ""
    echo "Wait 3 seconds, then in other terminals:"
    echo ""
    echo "Terminal 2 - Validator 1:"
    echo "  cd $SCRIPT_DIR/validator1"
    echo "  bash start-validator-1.17.sh"
    echo ""
    echo "Terminal 3 - Validator 2:"
    echo "  cd $SCRIPT_DIR/validator2"
    echo "  bash start-validator-1.17.sh"
    echo ""
    echo "Terminal 4 - Setup Peers:"
    echo "  cd $SCRIPT_DIR"
    echo "  python3 setup_peers.py"
    echo ""
    
    # Offer to continue anyway
    read -p "Continue without tmux? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

