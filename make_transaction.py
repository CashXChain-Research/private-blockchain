#!/usr/bin/env python3
"""
Macht mehrere Transaktionen im Hintergrund
"""

from web3 import Web3
import time
import json
import os

# Verbindung
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# Validator 1 Keystore-Verzeichnis
keystore_dir = "./validator1/data/keystore"
password_file = "./validator1/password.txt"

# Hole Password
with open(password_file, 'r') as f:
    password = f.read().strip()

# Lade Account aus Keystore
if os.path.exists(keystore_dir):
    keyfiles = os.listdir(keystore_dir)
    if keyfiles:
        keyfile_path = os.path.join(keystore_dir, keyfiles[0])
        
        with open(keyfile_path, 'r') as f:
            keystore = json.load(f)
        
        # Entschlüssele private key
        account = w3.eth.account.from_key(
            w3.eth.account.decrypt(keystore, password)
        )
        
        sender = account.address
        print(f"✅ Sender Account: {sender}")
        print(f"   Balance: {Web3.from_wei(w3.eth.get_balance(sender), 'ether')} ETH")
        
        # Ziel-Address (zweiter Validator oder eine Test-Adresse)
        recipient = "0x1234567890123456789012345678901234567890"
        amount = Web3.to_wei(0.1, 'ether')
        
        # Mache mehrere Transaktionen
        for i in range(3):
            try:
                nonce = w3.eth.get_transaction_count(sender)
                
                tx = {
                    'from': sender,
                    'to': recipient,
                    'value': amount,
                    'gas': 21000,
                    'gasPrice': w3.eth.gas_price,
                    'nonce': nonce,
                    'chainId': w3.eth.chain_id,
                }
                
                # Signiere Transaktion
                signed_tx = w3.eth.account.sign_transaction(tx, account.key)
                
                # Sende Transaktion
                tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
                print(f"\n🔄 Transaktion {i+1} gesendet!")
                print(f"   Hash: {tx_hash.hex()}")
                
                # Warte auf Bestätigung
                receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=30)
                print(f"   ✅ Bestätigt! Block: {receipt['blockNumber']}")
                
                time.sleep(2)
                
            except Exception as e:
                print(f"❌ Fehler bei Transaktion {i+1}: {str(e)}")
                time.sleep(2)

print("\n✅ Alle Transaktionen abgeschlossen!")
