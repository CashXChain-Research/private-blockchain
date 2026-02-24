# ⚡ Quick Start Guide

Starten Sie Ihre private Ethereum-Blockchain in weniger als 5 Minuten!

## 🪟 Windows

```powershell
# 1. Öffne PowerShell im Blockchain-Verzeichnis
cd D:\Daten\Korbinian\Arbeit\CashXChain\private-blockchain

# 2. Starte alles mit einem Befehl
.\start-all.bat

# 3. Warte 10-15 Sekunden bis alle Fenster aktiv sind
# 4. Fertig! Blockchain läuft. 🎉
```

**Was passiert:**
- ✅ Beacon Client startet (Port 3500)
- ✅ Validator 1 startet (Port 8545)
- ✅ Validator 2 startet (Port 8547)  
- ✅ Peers verbinden sich automatisch
- ✅ Block-Produktion beginnt

---

## 🍎 macOS

```bash
# 1. Navigiere ins Blockchain-Verzeichnis
cd /path/to/private-blockchain

# 2. Mach das Start-Skript ausführbar (nur beim ersten Mal)
chmod +x start-all.sh

# 3. Starte alles
./start-all.sh

# 4. Fertig! 🎉
```

**Voraussetzungen:**
```bash
# Geth installieren (falls nicht vorhanden)
brew tap ethereum/ethereum
brew install ethereum

# Python 3 (falls nicht vorhanden)
brew install python3
```

---

## 🐧 Linux (Ubuntu/Debian)

```bash
# 1. Navigiere ins Blockchain-Verzeichnis
cd /path/to/private-blockchain

# 2. Mach das Start-Skript ausführbar
chmod +x start-all.sh

# 3. Starte alles
./start-all.sh

# 4. Fertig! 🎉
```

**Voraussetzungen:**
```bash
# Geth installieren
wget https://gethstore.blob.core.windows.net/builds/geth-linux-amd64-latest.tar.gz
tar -xzf geth-linux-amd64-latest.tar.gz
sudo mv geth-linux-amd64-*/geth /usr/local/bin/

# Python 3 (üblicherweise vorinstalliert)
sudo apt install -y python3 python3-pip
```

---

## ✅ Testen der Blockchain

### Block-Höhe prüfen

```bash
# PowerShell (Windows)
$json = '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
Invoke-WebRequest -Uri "http://127.0.0.1:8545" -Method POST `
  -ContentType "application/json" -Body $json -UseBasicParsing | 
  Select-Object -ExpandProperty Content | ConvertFrom-Json
```

```bash
# curl (macOS/Linux)
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}' \
  http://127.0.0.1:8545 | jq
```

**Erwartete Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0x0"  // Block-Nummer (Hex)
}
```

### Netzwerk-Status

```bash
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"admin_peerCount","params":[],"id":1}' \
  http://127.0.0.1:8545
```

**Sollte zeigen:**
```json
{"jsonrpc":"2.0","id":1,"result":"0x1"}  // 1 Peer verbunden ✅
```

---

## 🔗 Wichtige URLs

| Service | URL |
|---------|-----|
| **Validator 1** | http://127.0.0.1:8545 |
| **Validator 2** | http://127.0.0.1:8547 |
| **Beacon Client** | http://127.0.0.1:3500 |

---

## 📋 Was mache ich mit meiner Blockchain?

### 1️⃣ Smart Contract deployen

```javascript
const Web3 = require('web3');
const web3 = new Web3('http://127.0.0.1:8545');

// Contract deployen (Solidity kompiliert)
const contract = new web3.eth.Contract(ABI);
contract.deploy({ data: bytecode })
  .send({ from: '0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef', gas: 3000000 })
  .on('receipt', console.log);
```

### 2️⃣ Transaktionen senden

```bash
curl -X POST -H "Content-Type: application/json" \
  --data '{
    "jsonrpc":"2.0",
    "method":"eth_sendTransaction",
    "params":[{
      "from":"0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
      "to":"0xc15E38Ab4D201dCB9f6876387F8252675D28Be77",
      "value":"0x1000000000000000"
    }],
    "id":1
  }' \
  http://127.0.0.1:8545
```

### 3️⃣ Blockchain-Daten analysieren

```bash
# Block abrufen
curl -X POST --data '{
  "jsonrpc":"2.0",
  "method":"eth_getBlockByNumber",
  "params":["0x0",true],
  "id":1
}' http://127.0.0.1:8545 | jq
```

---

## 🚨 SOS - Fehlerbehandlung

### Problem: "Port already in use"

**Windows:**
```powershell
# Prozess auf Port 8545 beenden
netstat -ano | findstr :8545
taskkill /PID <PID> /F
```

**macOS/Linux:**
```bash
lsof -i :8545 | awk 'NR==2 {print $2}' | xargs kill -9
```

---

### Problem: "AssertionError: genesisHash mismatch"

**Ursache:** Alte Blockchain-Daten

**Lösung:**
```bash
# Windows PowerShell
Remove-Item -Path validator1/data/geth -Recurse -Force
Remove-Item -Path validator2/data/geth -Recurse -Force

# macOS/Linux
rm -rf validator1/data/geth validator2/data/geth

# Neu initialisieren
geth init --datadir validator1/data genesis.json
geth init --datadir validator2/data genesis.json

# Erneut starten
./start-all.bat  # oder ./start-all.sh
```

---

### Problem: "Cannot connect to http://127.0.0.1:8545"

**Ursache:** Geth nicht gestartet oder noch initialisierend

**Lösung:**
1. Warte 10 Sekunden nach Start
2. Prüfe Python Beacon-Client Output
3. Prüfe Geth Logs in den Terminal-Fenstern

---

## 📚 Nächste Schritte

Lesen Sie die **vollständige Dokumentation**:
- [README_COMPLETE.md](README_COMPLETE.md) - Detaillierte Anleitung für alle Plattformen
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) - Technische Details
- [genesis.json](genesis.json) - Blockchain-Konfiguration

---

## 💡 Pro-Tipps

**Web3.js mit Ihrer Blockchain verbinden:**
```javascript
const Web3 = require('web3');
const web3 = new Web3('http://127.0.0.1:8545');

console.log(web3.eth.accounts); // Accounts zeigen
```

**Geth konsol nutzen (interaktive RPC):**
```bash
geth attach http://127.0.0.1:8545
> eth.blockNumber
0
> eth.syncing
{...}
```

**Alle Logs ansehen (ohne Terminal-Fenster):**
```bash
# Redirect zu Datei hinzufügen:
geth ... > validator1.log 2>&1
tail -f validator1.log
```

---

**Viel Erfolg! 🚀**

Für weitere Hilfe: Siehe [README_COMPLETE.md](README_COMPLETE.md)
