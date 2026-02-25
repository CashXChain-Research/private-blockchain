#!/usr/bin/env python3
"""
Generiert automatisch Blöcke durch Transaktionen mit Keystore-Accounts
Signiert die Transaktionen lokal (offline signing)
"""

from web3 import Web3
from eth_account import Account
import json
import os
import time
import sys

# ═══════════════════════════════════════════════════════════════════════════
# KONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════

RPC_URL = "http://127.0.0.1:8545"
KEYSTORE_DIR = "./validator1/data/keystore"
PASSWORD = "password"

# ═══════════════════════════════════════════════════════════════════════════
# FUNKTIONEN
# ═══════════════════════════════════════════════════════════════════════════

def load_account_from_keystore(keystore_dir, password):
    """Lade ersten Account aus Keystore"""
    if not os.path.exists(keystore_dir):
        print(f"❌ Keystore nicht gefunden: {keystore_dir}")
        return None
    
    keyfiles = [f for f in os.listdir(keystore_dir) if f.startswith('UTC')]
    if not keyfiles:
        print(f"❌ Keine Keystore-Dateien gefunden!")
        return None
    
    keyfile_path = os.path.join(keystore_dir, keyfiles[0])
    
    try:
        with open(keyfile_path, 'r') as f:
            keystore = json.load(f)
        
        # Entschlüssele Private Key
        private_key = Account.decrypt(keystore, password)
        account = Account.from_key(private_key)
        
        print(f"✅ Account geladen: {account.address}")
        return account
    
    except Exception as e:
        print(f"❌ Fehler beim Laden des Accounts: {e}")
        return None


def main():
    print("=" * 70)
    print("🔄 BLOCK GENERATOR v2 - Mit Keystore-Accounts")
    print("=" * 70)
    
    # Verbinde zu Blockchain
    w3 = Web3(Web3.HTTPProvider(RPC_URL))
    
    for i in range(10):
        if w3.is_connected():
            print(f"✅ Verbunden: {RPC_URL}")
            print(f"   Chain ID: {w3.eth.chain_id}")
            print(f"   Block: {w3.eth.block_number}\n")
            break
        print(f"⏳ Versuch {i+1}/10...")
        time.sleep(1)
    else:
        print("❌ Konnte sich nicht verbinden!")
        return
    
    # Lade Account aus Keystore
    account = load_account_from_keystore(KEYSTORE_DIR, PASSWORD)
    if not account:
        return
    
    sender = account.address
    print(f"💰 Sende von: {sender}\n")
    
    # Generiere Blöcke
    block_count = 0
    tx_count = 0
    
    try:
        while True:
            try:
                current_block = w3.eth.block_number
                nonce = w3.eth.get_transaction_count(sender)
                
                # Transaktion an Test-Adresse
                recipient = f"0x{(tx_count % 256):02x}{'0' * 38}"
                
                # Erstelle Transaktion
                tx = {
                    'from': sender,
                    'to': recipient,
                    'value': Web3.to_wei(0.001, 'ether'),
                    'gas': 21000,
                    'gasPrice': w3.eth.gas_price,
                    'nonce': nonce,
                    'chainId': w3.eth.chain_id,
                }
                
                # Signiere lokal
                signed_tx = w3.eth.account.sign_transaction(tx, account.key)
                
                # Sende signierte Transaktion
                tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
                tx_count += 1
                
                print(f"[{time.strftime('%H:%M:%S')}] 📤 TX#{tx_count}: {tx_hash.hex()[:18]}...")
                
                # Warte auf Block
                time.sleep(1)
                new_block = w3.eth.block_number
                
                if new_block > current_block:
                    block_count += 1
                    print(f"             ✅ Block #{new_block}! (TX: {tx_count}, Blöcke: {block_count})\n")
                
                # Warte 5 Sekunden
                time.sleep(5)
                
            except Exception as e:
                print(f"⚠️  Fehler: {str(e)[:60]}")
                time.sleep(2)
    
    except KeyboardInterrupt:
        print(f"\n\n{'='*70}")
        print(f"⛔ Gestoppt!")
        print(f"   Transaktionen: {tx_count}")
        print(f"   Blöcke: {block_count}")
        print(f"   Finaler Block: {w3.eth.block_number}")
        print(f"{'='*70}")


if __name__ == "__main__":
    main()
