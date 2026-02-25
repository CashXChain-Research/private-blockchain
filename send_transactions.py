#!/usr/bin/env python3
"""
Sendet Testtransaktionen via geth attach
"""

import subprocess
import time

# Geth Console Befehle
commands = [
    "eth.sendTransaction({from: eth.accounts[0], to: '0x1111111111111111111111111111111111111111', value: web3.toWei(0.5, 'ether')})",
    "eth.sendTransaction({from: eth.accounts[0], to: '0x2222222222222222222222222222222222222222', value: web3.toWei(0.3, 'ether')})",
    "eth.sendTransaction({from: eth.accounts[0], to: '0x3333333333333333333333333333333333333333', value: web3.toWei(0.2, 'ether')})",
]

print("🔄 Starte Transaktionen...")

for i, cmd in enumerate(commands):
    print(f"\n📤 Transaktion {i+1}:")
    
    # Verwende geth attach mit echo
    result = subprocess.run(
        f"echo '{cmd}' | geth attach ./validator1/data/geth.ipc",
        shell=True,
        capture_output=True,
        text=True
    )
    
    if result.stdout:
        print(f"   ✅ {result.stdout.strip()}")
    if result.stderr:
        print(f"   ℹ️  {result.stderr.strip()}")
    
    time.sleep(2)

print("\n✅ Transaktionen abgeschlossen!")
