#!/usr/bin/env python3
"""
Minimal Beacon Client Mock for Geth 1.17+ with Clique PoA support.
Communicates with Geth via Engine API (execution layer JSON-RPC).
Coordinates block production between two validators using Clique consensus.

SECURITY: Implements JWT authentication for Engine API calls.
"""

import json
import time
import threading
import requests
import sys
import os
import hashlib
import hmac
import secrets
from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime

# Configuration
VALIDATOR1_RPC = "http://127.0.0.1:8545"
VALIDATOR2_RPC = "http://127.0.0.1:8547"
BEACON_PORT = 3500
BLOCK_TIME = 5  # seconds, same as genesis clique.period

# SECURITY: JWT Secret for Engine API authentication
JWT_SECRET_FILE = "jwt-secret.txt"
JWT_SECRET = None
AUTHENTICATED_CLIENTS = {}

class RequestCounter:
    """Track JSON-RPC request IDs and responses"""
    def __init__(self):
        self.last_payload_attrs = {}
        self.seal_request_count = {}
        self.request_times = {}

counter = RequestCounter()

def load_or_create_jwt_secret():
    """Load JWT secret from file or create a new one"""
    global JWT_SECRET
    
    if os.path.exists(JWT_SECRET_FILE):
        with open(JWT_SECRET_FILE, 'r') as f:
            JWT_SECRET = f.read().strip()
        print(f"[SECURITY] JWT secret loaded from {JWT_SECRET_FILE}", file=sys.stderr)
    else:
        # Generate new 32-byte random secret
        JWT_SECRET = secrets.token_hex(32)
        try:
            # Create file with restricted permissions
            with open(JWT_SECRET_FILE, 'w') as f:
                f.write(JWT_SECRET)
            # On Unix-like systems, restrict permissions
            if hasattr(os, 'chmod'):
                os.chmod(JWT_SECRET_FILE, 0o600)
            print(f"[SECURITY] JWT secret created and saved to {JWT_SECRET_FILE}", file=sys.stderr)
        except Exception as e:
            print(f"[SECURITY] WARNING: Could not save JWT secret: {e}", file=sys.stderr)

def verify_jwt_token(token):
    """Verify JWT token (simplified for Engine API)"""
    if not JWT_SECRET:
        return False
    
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return False
        
        header, payload, signature = parts
        
        # Verify signature
        expected_sig = hmac.new(
            JWT_SECRET.encode(),
            f"{header}.{payload}".encode(),
            hashlib.sha256
        ).hexdigest()[:32]
        
        return signature == expected_sig
    except:
        return False

def generate_jwt_token():
    """Generate a valid JWT token for internal use"""
    if not JWT_SECRET:
        return None
    
    try:
        import base64
        header = base64.b64encode(json.dumps({"alg": "HS256"}).encode()).decode().rstrip('=')
        payload = base64.b64encode(json.dumps({"iat": int(time.time())}).encode()).decode().rstrip('=')
        
        signature = hmac.new(
            JWT_SECRET.encode(),
            f"{header}.{payload}".encode(),
            hashlib.sha256
        ).hexdigest()[:32]
        
        return f"{header}.{payload}.{signature}"
    except:
        return None

def json_rpc_call(url, method, params=None, timeout=5):
    """Make a JSON-RPC call to Geth with authentication"""
    if params is None:
        params = []
    
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": int(time.time() * 1000) % 100000
    }
    
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {generate_jwt_token()}"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=timeout)
        data = response.json()
        
        if "error" in data:
            print(f"[ENGINE] {method}: error code {data['error'].get('code')}", file=sys.stderr)
            return None
        
        return data.get("result")
    except Exception as e:
        print(f"[ENGINE] RPC call failed ({method}): connection error", file=sys.stderr)
        return None

def get_current_timestamp():
    """Get current Unix timestamp"""
    return int(time.time())

class EngineAPIHandler(BaseHTTPRequestHandler):
    """Handle Engine API requests from Geth"""
    
    def do_POST(self):
        """Handle POST requests"""
        try:
            # SECURITY: Check authorization header
            auth_header = self.headers.get('Authorization', '')
            if not auth_header.startswith('Bearer '):
                self.send_error(401, "Unauthorized: Missing or invalid Authorization header")
                return
            
            token = auth_header[7:]  # Remove 'Bearer ' prefix
            
            # Store client connection (simplified check)
            client_addr = self.client_address[0]
            if client_addr not in AUTHENTICATED_CLIENTS:
                if not verify_jwt_token(token):
                    self.send_error(401, "Unauthorized: Invalid token")
                    return
                AUTHENTICATED_CLIENTS[client_addr] = time.time()
            else:
                # Verify token is still fresh (within 1 hour)
                if time.time() - AUTHENTICATED_CLIENTS[client_addr] > 3600:
                    del AUTHENTICATED_CLIENTS[client_addr]
                    if not verify_jwt_token(token):
                        self.send_error(401, "Unauthorized: Token expired")
                        return
            
            # Rate limiting check (max 100 requests per second per client)
            if client_addr in counter.request_times:
                recent_requests = [t for t in counter.request_times[client_addr] if time.time() - t < 1]
                if len(recent_requests) > 100:
                    self.send_error(429, "Too Many Requests")
                    return
                counter.request_times[client_addr] = recent_requests + [time.time()]
            else:
                counter.request_times[client_addr] = [time.time()]
            
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length).decode('utf-8')
            request_data = json.loads(body)
            
            method = request_data.get('method', '')
            params = request_data.get('params', [])
            req_id = request_data.get('id', 0)
            
            # Log only method name, not parameters (security: don't log sensitive data)
            print(f"[ENGINE] {method}", file=sys.stderr)
            
            response = self.handle_engine_method(method, params, req_id)
            
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('X-Frame-Options', 'DENY')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON")
        except Exception as e:
            # Don't leak error details
            print(f"[ENGINE] Request error: {type(e).__name__}", file=sys.stderr)
            self.send_error(500, "Internal Server Error")
    
    def handle_engine_method(self, method, params, req_id):
        """Handle Engine API methods"""
        
        if method == "engine_exchangeCapabilities":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": [
                    "engine_newPayloadV1",
                    "engine_forkchoiceUpdatedV1",
                    "engine_getPayloadV1"
                ]
            }
        
        elif method == "engine_forkchoiceUpdatedV1":
            return self.handle_forkchoice_updated(params, req_id)
        
        elif method == "engine_newPayloadV1":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "status": "VALID",
                    "latestValidHash": None,
                    "validationError": None
                }
            }
        
        elif method == "engine_getPayloadV1":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "baseFeePerGas": "0x1",
                    "blockHash": "0x" + "0" * 64,
                    "blockNumber": "0x0",
                    "coinbase": "0x" + "0" * 40,
                    "gasLimit": "0x7a1200",
                    "gasUsed": "0x0",
                    "logsBloom": "0x" + "0" * 512,
                    "miner": "0x" + "0" * 40,
                    "mixHash": "0x" + "0" * 64,
                    "nonce": "0x0",
                    "number": "0x0",
                    "parentHash": "0x" + "0" * 64,
                    "receiptsRoot": "0x562e2a76145f3287ca4e3fb058d76d02bc58476324c9da0b688186b5bc8b6f67",
                    "stateRoot": "0x56e81f171bcc55a6ff8345e692c0f86e5b48e01b996cadc001622fb5e363b421",
                    "timestamp": hex(get_current_timestamp()),
                    "transactions": []
                }
            }
        
        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {
                    "code": -32601,
                    "message": f"Method not found"
                }
            }
    
    def handle_forkchoice_updated(self, params, req_id):
        """Handle forkchoiceUpdatedV1 - coordinates block production"""
        
        if len(params) < 2:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "payloadStatus": {
                        "status": "INVALID",
                        "latestValidHash": None,
                        "validationError": "Invalid params"
                    },
                    "payloadId": None
                }
            }
        
        state = params[0] if params else {}
        payload_attrs = params[2] if len(params) > 2 else None
        
        if payload_attrs:
            counter.last_payload_attrs = payload_attrs
        
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "payloadStatus": {
                    "status": "VALID",
                    "latestValidHash": state.get("headBlockHash", "0x" + "0" * 64) if state else None,
                    "validationError": None
                },
                "payloadId": None
            }
        }
    
    def log_message(self, format, *args):
        """Suppress default logging to prevent info leaks"""
        return

def beacon_sync_loop():
    """Background loop that simulates beacon client consensus"""
    validators = [VALIDATOR1_RPC, VALIDATOR2_RPC]
    current_validator = 0
    
    print("[BEACON] Block production loop started", file=sys.stderr)
    time.sleep(3)
    
    while True:
        try:
            validator_url = validators[current_validator]
            json_rpc_call(validator_url, "miner_start", timeout=2)
            
            current_validator = (current_validator + 1) % len(validators)
            time.sleep(BLOCK_TIME)
            
        except Exception as e:
            time.sleep(1)

def main():
    """Start the beacon client mock"""
    
    print(f"[BEACON] Beacon Client starting...", file=sys.stderr)
    
    # Load or create JWT secret
    load_or_create_jwt_secret()
    
    print(f"[BEACON] Engine API on port {BEACON_PORT}", file=sys.stderr)
    print(f"[BEACON] Authentication: JWT token required", file=sys.stderr)
    
    # Start background sync loop
    sync_thread = threading.Thread(target=beacon_sync_loop, daemon=True)
    sync_thread.start()
    
    # Start HTTP server
    server = HTTPServer(('127.0.0.1', BEACON_PORT), EngineAPIHandler)
    print(f"[BEACON] Ready", file=sys.stderr)
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("[BEACON] Shutting down", file=sys.stderr)
        server.shutdown()

if __name__ == '__main__':
    main()

    
    def handle_engine_method(self, method, params, req_id):
        """Handle Engine API methods"""
        
        if method == "engine_exchangeCapabilities":
            # Declare what we support
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": [
                    "engine_newPayloadV1",
                    "engine_forkchoiceUpdatedV1",
                    "engine_getPayloadV1"
                ]
            }
        
        elif method == "engine_forkchoiceUpdatedV1":
            # Geth is requesting to update fork choice and possibly produce a block
            return self.handle_forkchoice_updated(params, req_id)
        
        elif method == "engine_newPayloadV1":
            # Geth is submitting a new payload (block)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "status": "VALID",
                    "latestValidHash": None,
                    "validationError": None
                }
            }
        
        elif method == "engine_getPayloadV1":
            # Beacon client requesting payload
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "baseFeePerGas": "0x1",
                    "blockHash": "0x" + "0" * 64,
                    "blockNumber": "0x0",
                    "coinbase": "0x" + "0" * 40,
                    "gasLimit": "0x7a1200",
                    "gasUsed": "0x0",
                    "logsBloom": "0x" + "0" * 512,
                    "miner": "0x" + "0" * 40,
                    "mixHash": "0x" + "0" * 64,
                    "nonce": "0x0",
                    "number": "0x0",
                    "parentHash": "0x" + "0" * 64,
                    "receiptsRoot": "0x562e2a76145f3287ca4e3fb058d76d02bc58476324c9da0b688186b5bc8b6f67",
                    "stateRoot": "0x56e81f171bcc55a6ff8345e692c0f86e5b48e01b996cadc001622fb5e363b421",
                    "timestamp": hex(get_current_timestamp()),
                    "transactions": []
                }
            }
        
        else:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {
                    "code": -32601,
                    "message": f"Method not found: {method}"
                }
            }
    
    def handle_forkchoice_updated(self, params, req_id):
        """Handle forkchoiceUpdatedV1 - coordinates block production"""
        
        if len(params) < 2:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "payloadStatus": {
                        "status": "INVALID",
                        "latestValidHash": None,
                        "validationError": "Missing params"
                    },
                    "payloadId": None
                }
            }
        
        state = params[0]  # forkchoiceState
        payload_attrs = params[2] if len(params) > 2 else None  # payloadAttributes
        
        # Store for potential block production
        if payload_attrs:
            counter.last_payload_attrs = payload_attrs
        
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "payloadStatus": {
                    "status": "VALID",
                    "latestValidHash": state.get("headBlockHash", "0x" + "0" * 64),
                    "validationError": None
                },
                "payloadId": None
            }
        }
    
    def log_message(self, format, *args):
        """Suppress default logging"""
        return

def trigger_block_production(url):
    """Trigger block production by calling miner_start or eth_sendTransaction"""
    try:
        # Try to get miner status
        json_rpc_call(url, "miner_start", timeout=2)
        return True
    except:
        return False

def beacon_sync_loop():
    """
    Background loop that simulates beacon client consensus.
    Periodically triggers block production on validators in round-robin fashion.
    """
    current_validator = 0
    validators = [VALIDATOR1_RPC, VALIDATOR2_RPC]
    
    print("[BEACON] Starting block production loop...")
    time.sleep(3)  # Wait for Geth to fully initialize
    
    while True:
        try:
            # Rotate between validators every BLOCK_TIME seconds
            validator_url = validators[current_validator]
            
            # Try to start miner (some versions have this)
            json_rpc_call(validator_url, "miner_start", timeout=2)
            
            print(f"[BEACON] Block production tick on Validator {current_validator + 1}")
            
            current_validator = (current_validator + 1) % len(validators)
            time.sleep(BLOCK_TIME)
            
        except Exception as e:
            print(f"[BEACON] Sync loop error: {e}", file=sys.stderr)
            time.sleep(1)

def main():
    """Start the beacon client mock"""
    
    print(f"[BEACON] Starting Beacon Client Mock on port {BEACON_PORT}")
    print(f"[BEACON] Block time: {BLOCK_TIME}s")
    print(f"[BEACON] Validator1 URL: {VALIDATOR1_RPC}")
    print(f"[BEACON] Validator2 URL: {VALIDATOR2_RPC}")
    
    # Start background sync loop
    sync_thread = threading.Thread(target=beacon_sync_loop, daemon=True)
    sync_thread.start()
    
    # Start HTTP server
    server = HTTPServer(('127.0.0.1', BEACON_PORT), EngineAPIHandler)
    print(f"[BEACON] Ready to accept Engine API calls on http://127.0.0.1:{BEACON_PORT}")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[BEACON] Shutting down...")
        server.shutdown()

if __name__ == '__main__':
    main()
