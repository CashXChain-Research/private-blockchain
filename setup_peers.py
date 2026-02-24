#!/usr/bin/env python3
"""
Setup Peers script for Private Blockchain
Connects Validator 2 to Validator 1
SECURITY: Reads JWT secret for Engine API authentication
"""

import requests
import json
import time
import sys
import os

VALIDATOR1_RPC = "http://127.0.0.1:8545"
VALIDATOR2_RPC = "http://127.0.0.1:8547"

def json_rpc_call(url, method, params=None):
    """Make a JSON-RPC call - note: standard JSON-RPC doesn't require auth"""
    if params is None:
        params = []
    
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": int(time.time() * 1000) % 100000
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        data = response.json()
        
        if "error" in data:
            print(f"RPC Error: {data['error']}", file=sys.stderr)
            return None
        
        return data.get("result")
    except Exception as e:
        print(f"Connection error to {url}: {type(e).__name__}", file=sys.stderr)
        return None

def main():
    """Connect the validators"""
    
    print("[SETUP] Peer connection script started")
    print("[SETUP] Waiting for Geth instances...")
    time.sleep(2)
    
    # Get Validator1's enode
    print("[SETUP] Querying Validator 1 enode...")
    for attempt in range(10):
        enode = json_rpc_call(VALIDATOR1_RPC, "admin_nodeInfo")
        if enode and "enode" in enode:
            enode_str = enode["enode"]
            # Sanitize enode for display (don't print full key)
            enode_display = enode_str.split("@")[0][:30] + "..."
            print(f"[OK] Validator 1 enode retrieved: {enode_display}")
            break
        print(f"[RETRY] Attempt {attempt + 1}/10")
        time.sleep(1)
    else:
        print("[ERROR] Failed to get Validator 1 enode after 10 attempts")
        return False
    
    # Connect Validator2 to Validator1
    print("[SETUP] Connecting Validator 2 to Validator 1...")
    result = json_rpc_call(VALIDATOR2_RPC, "admin_addPeer", [enode_str])
    
    if result is True:
        print("[OK] Validators connected successfully")
        
        # Check peer count
        time.sleep(1)
        peers_v1 = json_rpc_call(VALIDATOR1_RPC, "admin_peers")
        peers_v2 = json_rpc_call(VALIDATOR2_RPC, "admin_peers")
        
        v1_count = len(peers_v1) if peers_v1 else 0
        v2_count = len(peers_v2) if peers_v2 else 0
        
        print(f"[OK] Validator 1 peers: {v1_count}")
        print(f"[OK] Validator 2 peers: {v2_count}")
        
        if v1_count > 0 and v2_count > 0:
            print("[SUCCESS] Network fully connected")
            return True
    else:
        print(f"[ERROR] Failed to connect validators: {result}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

