#!/usr/bin/env python3
"""
Sendet Transaktionen nachdem Account entsperrt wurde
"""

from web3 import Web3
import time
import subprocess

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# Warte bis Verbindung aktiv ist
for i in range(10):
    if w3.is_connected():
        print("✅ Verbunden zum Blockchain!")
        break
    print(f"⏳ Verbindung Versuch {i+1}...")
    time.sleep(1)
else:
    print("❌ Konnte sich nicht verbinden")
    exit(1)

# Entsperre Account via geth personal
try:
    print("🔓 Entsperre Account via geth...")
    result = subprocess.run(
        ["geth", "attach", "./validator1/data/geth.ipc", 
         "-exec", "personal.unlockAccount(eth.accounts[0], 'password', 0)"],
        capture_output=True, text=True, timeout=5
    )
    print(result.stdout + result.stderr)
except Exception as e:
    print(f"ℹ️  Info: {e}")

# Versuche Transaktionen zu senden
try:
    accounts = w3.eth.accounts
    print(f"✅ Verfügbare Accounts: {len(accounts)}")
    
    if len(accounts) > 0:
        sender = accounts[0]
        print(f"📤 Sende Transaktionen von: {sender}")
        
        for i in range(3):
            recipient = f"0x{i+1:040x}"
            
            tx_hash = w3.eth.send_transaction({
                'from': sender,
                'to': recipient,
                'value': Web3.to_wei(0.1, 'ether'),
            })
            
            print(f"✅ Tx {i+1} gesendet: {tx_hash.hex()}")
            time.sleep(2)
    
except Exception as e:
    print(f"❌ Fehler: {e}")

print("✅ Fertig!")
