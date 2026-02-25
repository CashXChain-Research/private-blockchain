#!/usr/bin/env python3
"""
Generiert alle 5 Sekunden neue Blöcke durch regelmäßige Transaktionen
"""

from web3 import Web3
import time
import sys

# Verbindung zu Validator1
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

print("=" * 70)
print("🔄 BLOCK GENERATOR - Erzeugt alle 5 Sekunden neue Blöcke")
print("=" * 70)

# Warte auf Verbindung
for i in range(10):
    if w3.is_connected():
        print(f"✅ Verbunden zu: http://127.0.0.1:8545")
        print(f"   Chain ID: {w3.eth.chain_id}")
        print(f"   Block: {w3.eth.block_number}\n")
        break
    print(f"⏳ Verbindung Versuch {i+1}/10...")
    time.sleep(1)
else:
    print("❌ Konnte sich nicht verbinden!")
    sys.exit(1)

# Hole Account
try:
    accounts = w3.eth.accounts
    if not accounts:
        print("❌ Keine Accounts verfügbar!")
        sys.exit(1)
    
    sender = accounts[0]
    print(f"📤 Sende Transaktionen von: {sender[:10]}...{sender[-8:]}\n")
    
except Exception as e:
    print(f"❌ Fehler beim Abrufen der Accounts: {e}")
    sys.exit(1)

# Loop: Sende alle 5 Sekunden eine Transaktion
block_count = 0
tx_count = 0

try:
    while True:
        try:
            current_block = w3.eth.block_number
            
            # Zieladdresse (Test-Addresse)
            recipient = f"0x{(tx_count % 256):02x}{'0' * 38}"
            
            # Sende Transaktion
            tx_hash = w3.eth.send_transaction({
                'from': sender,
                'to': recipient,
                'value': Web3.to_wei(0.001, 'ether'),  # 0.001 ETH
                'gas': 21000,
            })
            
            tx_count += 1
            
            # Warte auf Block
            print(f"[{time.strftime('%H:%M:%S')}] 📤 TX#{tx_count}: {tx_hash.hex()[:20]}...")
            
            # Neue Block produziert?
            time.sleep(1)
            new_block = w3.eth.block_number
            
            if new_block > current_block:
                block_count += 1
                print(f"             ✅ Neuer Block #{new_block} erzeugt! (TX: {tx_count}, Blöcke: {block_count})\n")
            
            # Warte 5 Sekunden bis zur nächsten Transaktion
            time.sleep(5)
            
        except Exception as e:
            print(f"⚠️  Fehler: {str(e)[:80]}")
            time.sleep(2)
            
except KeyboardInterrupt:
    print(f"\n\n{'='*70}")
    print(f"⛔ Gestoppt!")
    print(f"   Transaktionen gesendet: {tx_count}")
    print(f"   Blöcke erzeugt: {block_count}")
    print(f"   Finaler Block: {w3.eth.block_number}")
    print(f"{'='*70}")
    sys.exit(0)
