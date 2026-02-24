# Private Ethereum Proof-of-Authority (PoA) Blockchain mit Geth 1.17+

Eine vollständig funktionsfähige private Ethereum-Blockchain basierend auf **Clique Consensus** mit modernen **Geth 1.17.x**, **Post-Merge Engineering APIs** und einem **Python-basierten Beacon-Client-Mock**.

**Status**: ✅ Getestet auf Windows, macOS und Linux  
**Geth-Version**: 1.17.0+  
**Konsens**: Proof-of-Authority (Clique)  
**Block-Zeit**: 5 Sekunden  
**Validatoren**: 2 Knoten  
**Netzwerk-ID**: 1515

---

## 📋 Inhaltsverzeichnis

1. [Überblick](#überblick)
2. [Systemanforderungen](#systemanforderungen)
3. [Installation](#installation)
   - [Windows](#windows)
   - [macOS](#macos)
   - [Linux](#linux)
4. [Inbetriebnahme](#inbetriebnahme)
5. [Testen der Blockchain](#testen-der-blockchain)
6. [Architektur](#architektur)
7. [Troubleshooting](#troubleshooting)
8. [API-Referenz](#api-referenz)

---

## 🔍 Überblick

Dieses Projekt implementiert eine **private, lokale Ethereum-Blockchain** mit:

- **Clique Consensus** (Proof-of-Authority): Deterministische Block-Produktion ohne Mining
- **2 Validatoren**: Autonome Geth-Knoten mit vollständiger Blockchain-Kopie
- **Beacon-Client Mock** (Python): Koordiniert Block-Produktion analog zu Ethereum Post-Merge
- **Engine API**: Moderne JSON-RPC-Schnittstelle für Konsens-Koordination
- **Automatisches Setup**: Ein-Klick-Installation und Netzwerk-Konfiguration

### Anwendungsfälle

✅ Ethereum-Entwicklung und Testing locally  
✅ Smart-Contract Deployment ohne Gas-Kosten  
✅ Blockchain-Architektur Education  
✅ Netzwerk-Simulationen und Proof-of-Concepts  
✅ Clique PoA Konsens-Struktur studieren  

---

## 🖥️ Systemanforderungen

| Anforderung | Minimum | Empfohlen |
|-------------|---------|-----------|
| **RAM** | 2 GB | 4 GB |
| **Disk** | 2 GB | 4 GB |
| **Geth** | 1.17.0 | 1.17.x (Latest) |
| **Python** | 3.7+ | 3.10+ |
| **OS** | Windows/macOS/Linux | - |

### Erforderliche Software

```
• Geth (Go Ethereum): https://geth.ethereum.org/downloads
• Python 3.7+: https://www.python.org/downloads
• Git (optional): https://git-scm.com/downloads
```

---

## 📥 Installation

### Windows

#### 1️⃣ Geth installieren

**Option A: Chocolatey (empfohlen)**

```powershell
# Öffne PowerShell als Administrator
Set-ExecutionPolicy Bypass -Scope Process -Force
iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))

# Geth installieren
choco install geth -y
```

**Option B: Direkt herunterladen**

Laden Sie den Windows-Installer herunter:
```
https://gethstore.blob.core.windows.net/builds/geth-windows-amd64-latest.exe
```

Führen Sie den Installer aus und fügen Sie Geth zum PATH hinzu.

#### 2️⃣ Python installieren

```powershell
choco install python3 -y
```

Oder laden Sie Python herunter von: https://www.python.org/downloads

#### 3️⃣ Projekt klonen/vorbereiten

```powershell
cd C:\Users\YourUsername\Projects  # oder beliebiger Ordner
git clone https://github.com/YourRepo/private-blockchain.git
cd private-blockchain
```

#### 4️⃣ Abhängigkeiten installieren (optional)

```powershell
pip install requests
```

#### 5️⃣ Blockchains initialisieren

```powershell
cd D:\Daten\Korbinian\Arbeit\CashXChain\private-blockchain

# Validator-Konten erstellen (falls noch nicht geschehen)
geth account new --datadir validator1/data --password validator1/password.txt
geth account new --datadir validator2/data --password validator2/password.txt

# Genesis-Block initialisieren
geth init --datadir validator1/data genesis.json
geth init --datadir validator2/data genesis.json
```

**Fertig!** 🎉

---

### macOS

#### 1️⃣ Geth installieren

**Option A: Homebrew (empfohlen)**

```bash
brew tap ethereum/ethereum
brew install ethereum
```

**Option B: Direkt vom Geth Binary**

```bash
curl -O https://gethstore.blob.core.windows.net/builds/geth-darwin-amd64-latest.tar.gz
tar -xzf geth-darwin-amd64-latest.tar.gz
sudo mv geth-darwin-amd64-* /usr/local/bin/geth
chmod +x /usr/local/bin/geth
```

#### 2️⃣ Python installieren

macOS kam mit Python 2, daher installieren Sie Python 3:

```bash
brew install python3
```

Oder laden Sie herunter von: https://www.python.org/downloads

#### 3️⃣ Projekt klonen

```bash
git clone https://github.com/YourRepo/private-blockchain.git
cd private-blockchain
```

#### 4️⃣ Abhängigkeiten installieren

```bash
pip3 install requests
```

#### 5️⃣ Blockchains initialisieren

```bash
# Validator-Konten erstellen
geth account new --datadir validator1/data --password validator1/password.txt
geth account new --datadir validator2/data --password validator2/password.txt

# Genesis-Block initialisieren
geth init --datadir validator1/data genesis.json
geth init --datadir validator2/data genesis.json
```

**Fertig!** 🎉

---

### Linux (Ubuntu/Debian)

#### 1️⃣ Abhängigkeiten installieren

```bash
sudo apt update
sudo apt install -y build-essential python3 python3-pip git
```

#### 2️⃣ Geth installieren

```bash
# Aktuelle Geth Binary herunterladen
cd /tmp
wget https://gethstore.blob.core.windows.net/builds/geth-linux-amd64-latest.tar.gz
tar -xzf geth-linux-amd64-latest.tar.gz
sudo mv geth-linux-amd64-*/geth /usr/local/bin/
chmod +x /usr/local/bin/geth

# Verifizieren
geth version
```

#### 3️⃣ Python-Abhängigkeiten

```bash
pip3 install requests
```

#### 4️⃣ Projekt klonen

```bash
git clone https://github.com/YourRepo/private-blockchain.git
cd private-blockchain
```

#### 5️⃣ Blockchains initialisieren

```bash
# Validator-Konten erstellen
geth account new --datadir validator1/data --password validator1/password.txt
geth account new --datadir validator2/data --password validator2/password.txt

# Genesis-Block initialisieren
geth init --datadir validator1/data genesis.json
geth init --datadir validator2/data genesis.json
```

**Fertig!** 🎉

---

## 🚀 Inbetriebnahme

### Windows (Einfach - Ein Klick)

```powershell
cd D:\Daten\Korbinian\Arbeit\CashXChain\private-blockchain
.\start-all.bat
```

Dies öffnet automatisch 3 neue PowerShell-Fenster:
1. **Beacon Client** (Port 3500)
2. **Validator 1** (Port 8545)
3. **Validator 2** (Port 8547)

Nach ~10 Sekunden verbinden sich die Validatoren automatisch.

---

### macOS/Linux (Manuell in separaten Terminals)

**Terminal 1 - Beacon Client:**
```bash
python3 beacon_client.py
```

Warten Sie auf die Meldung: `Ready to accept Engine API calls on http://127.0.0.1:3500`

**Terminal 2 - Validator 1:**
```bash
cd validator1
# Bearbeite startup script und führe aus:
geth \
  --syncmode full \
  --datadir ./data \
  --networkid 1515 \
  --http \
  --http.addr 127.0.0.1 \
  --http.port 8545 \
  --http.api eth,net,web3,miner,admin,debug \
  --http.corsdomain "*" \
  --port 30303 \
  --authrpc.port 8551 \
  --authrpc.addr 127.0.0.1 \
  --authrpc.vhosts localhost \
  --ipcdisable \
  --nodiscover \
  --verbosity 3
```

**Terminal 3 - Validator 2:**
```bash
cd validator2
geth \
  --syncmode full \
  --datadir ./data \
  --networkid 1515 \
  --http \
  --http.addr 127.0.0.1 \
  --http.port 8547 \
  --http.api eth,net,web3,miner,admin,debug \
  --http.corsdomain "*" \
  --port 30304 \
  --authrpc.port 8552 \
  --authrpc.addr 127.0.0.1 \
  --authrpc.vhosts localhost \
  --ipcdisable \
  --nodiscover \
  --verbosity 3
```

**Terminal 4 - Peers verbinden:**
```bash
python3 setup_peers.py
```

---

## ✅ Testen der Blockchain

### 1️⃣ Block-Höhe prüfen

```powershell
# PowerShell
$json = '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
$response = Invoke-WebRequest -Uri "http://127.0.0.1:8545" -Method POST `
  -ContentType "application/json" -Body $json -UseBasicParsing
$response.Content | ConvertFrom-Json
```

```bash
# macOS/Linux
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}' \
  http://127.0.0.1:8545
```

### 2️⃣ Netzwerk-Status

```bash
# Peer-Anzahl
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"admin_peerCount","params":[],"id":1}' \
  http://127.0.0.1:8545
```

### 3️⃣ Account-Info

```bash
# Balance eines Accounts
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_getBalance","params":["0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef","latest"],"id":1}' \
  http://127.0.0.1:8545
```

### 4️⃣ Version-Info

```bash
curl -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}' \
  http://127.0.0.1:8545
```

---

## 🏗️ Architektur

```
┌─────────────────────────────────────────────────────────────┐
│  Beacon Client Mock (Python)                                │
│  - Engine API Implementation                                │
│  - Block Production Coordination                            │
│  - Listens on http://127.0.0.1:3500                        │
└─────────────────────────────────────────────────────────────┘
        ↓                                    ↓
┌───────────────────────┐    ┌──────────────────────────┐
│   Validator 1 (Geth)  │    │   Validator 2 (Geth)     │
│   Port 8545 (HTTP)    │◄───┤   Port 8547 (HTTP)       │
│   Port 30303 (P2P)    │    │   Port 30304 (P2P)       │
│   Port 8551 (Auth)    │    │   Port 8552 (Auth)       │
│ Clique PoA Validator  │    │ Clique PoA Validator     │
│ 2GB Blockchain Data   │    │ 2GB Blockchain Data      │
└───────────────────────┘    └──────────────────────────┘

Validator Adressen:
├─ Validator 1: 0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef
└─ Validator 2: 0xc15E38Ab4D201dCB9f6876387F8252675D28Be77

Chain ID: 1515
Block Time: 5 Sekunden
Konsens: Clique (PoA)
```

### Dateistruktur

```
private-blockchain/
├── genesis.json                    # Genesis-Block-Konfiguration
├── genesis-documented.jsonc        # Dokumentierte Variante
├── beacon_client.py                # Beacon-Client Mock
├── setup_peers.py                  # Peer-Konfiguration
├── start-all.bat                   # Windows Master Start-Skript
├── init-validators.sh              # Linux/Mac Validator-Init
├── validator1/
│   ├── data/                       # Blockchain-Daten
│   ├── keystore/                   # Verschlüsselte Keys
│   ├── password.txt                # Account-Passwort
│   └── start-validator-1.17.bat    # Validator 1 Start (Windows)
└── validator2/
    ├── data/
    ├── keystore/
    ├── password.txt
    └── start-validator-1.17.bat    # Validator 2 Start (Windows)
```

---

## 🔧 Architektur-Details

### Clique Consensus

Das Netzwerk nutzt **Clique**, Ethereums Proof-of-Authority Konsensus-Mechanismus:

- **Deterministische Block-Produktion**: Validatoren wechseln sich in vordefinierten Runden ab
- **Block-Zeit**: 5 Sekunden (konfigurierbar in `genesis.json`)
- **Keine Mining-Kosten**: Validatoren signieren Blöcke, anstatt zu minen
- **Validator-Set**: In `extraData` des Genesis-Blocks definiert

### Backend-Struktur

**Backend = Execution Layer (Geth)**
- Führt Transaktionen aus
- Verwaltet Blockchain-Zustand
- Exponiert HTTP-RPC und Auth-RPC

**Beacon = Consensus Layer (Python Mock)**
- Koordiniert Block-Produktion
- Implementiert Ethereum Engine API
- Verbindet sich via Auth-RPC zu Backend

---

## 🐛 Troubleshooting

### Problem: "Port bereits in Benutzung"

```bash
# Windows - Prozess auf Port 8545 sehen
netstat -ano | findstr :8545

# macOS/Linux
lsof -i :8545
```

**Lösung**: Geth-Prozesse beenden oder Ports in Start-Skripten ändern.

---

### Problem: "Cannot connect to Beacon Client"

**Ursache**: Geth wartet auf Engine API auf Port 3500

**Lösung**:
```bash
# Beacon-Client Logs prüfen
python3 beacon_client.py
# Sollte zeigen: "Ready to accept Engine API calls on http://127.0.0.1:3500"
```

---

### Problem: "Peers können sich nicht verbinden"

**Ursache**: `nodiscover` flag und keine manuellen Peers

**Lösung**:
```bash
# Sicherstellen, dass beide Validatoren laufen
# Dann setup_peers.py ausführen
python3 setup_peers.py
```

---

### Problem: "No blocks produced" (Blöcke werden nicht erzeugt)

**Ursache**: Beacon-Client komplett initialisieren

**Lösung**:
1. Alle Prozesse neustarten
2. Auf 30 Sekunden warten
3. Block-Höhe mit `eth_blockNumber` prüfen

---

### Problem: Ungültige Accounts

Falls Validator-Konten fehlen:

```bash
# Konten neu erstellen
geth account new --datadir validator1/data --password validator1/password.txt
geth account new --datadir validator2/data --password validator2/password.txt

# Und Genesis neu initialisieren
rm -rf validator1/data/geth validator2/data/geth  # Alte Daten löschen
geth init --datadir validator1/data genesis.json
geth init --datadir validator2/data genesis.json
```

---

## 📡 API-Referenz

### Wichtige JSON-RPC Methods

#### eth_blockNumber
Aktuelle Block-Höhe abrufen

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
```

**Response**:
```json
{"jsonrpc":"2.0","id":1,"result":"0x100"}
```

---

#### eth_getBlockByNumber
Block-Details abrufen

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBlockByNumber","params":["0x0",true],"id":1}'
```

---

#### admin_peers
Verbundene Peers auflisten

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_peers","params":[],"id":1}'
```

---

#### eth_sendTransaction
Transaction senden

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc":"2.0",
    "method":"eth_sendTransaction",
    "params":[{
      "from":"0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
      "to":"0xc15E38Ab4D201dCB9f6876387F8252675D28Be77",
      "value":"0x1000000000000000"
    }],
    "id":1
  }'
```

---

## 📚 Weitere Ressourcen

- **Geth Dokumentation**: https://geth.ethereum.org/docs
- **Clique Spec**: https://github.com/ethereum/EIPs/blob/master/EIPS/eip-225.md
- **Engine API Spec**: https://github.com/ethereum/execution-apis/blob/main/src/engine/README.md
- **Ethereum JSON-RPC Spec**: https://eth.wiki/json-rpc/API

---

## 📝 Lizenz

MIT License - Siehe LICENSE Datei

---

## 👨‍💻 Beiträge

Beiträge sind willkommen! Bitte erstellen Sie einen PR mit:
- Testenachweise
- Dokumentation-Updates
- Kommentierte Code-Änderungen

---

**Viel Erfolg mit Ihrer privaten Ethereum-Blockchain! 🚀**
