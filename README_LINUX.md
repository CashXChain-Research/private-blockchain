# 🐧 Private Ethereum PoA Blockchain - Linux Setup & Anleitung

**Status**: ✅ Getestet auf Arch Linux / Linux-Systemen  
**Geth-Version**: 1.17.0+  
**Consensus**: Proof-of-Authority (Clique)  
**Block-Zeit**: 5 Sekunden  
**Validatoren**: 2 Knoten  
**Netzwerk-ID**: 1515

---

## 📋 Inhaltsverzeichnis

1. [Überblick](#überblick)
2. [Systemanforderungen](#systemanforderungen)
3. [Installation](#installation)
4. [Blockchain starten](#blockchain-starten)
5. [Mit der Blockchain interagieren](#mit-der-blockchain-interagieren)
6. [Troubleshooting](#troubleshooting)
7. [Weitere Ressourcen](#weitere-ressourcen)

---

## 🔍 Überblick

Diese private Ethereum-Blockchain ist für lokale Entwicklung und Tests ausgelegt. Sie verwendet:

- **Clique Consensus** (Proof-of-Authority): Keine energieintensive Mining-Prozesse
- **2 Validatoren**: Volle Peer-to-Peer Netzwerk-Simulation
- **Beacon-Client Mock** (Python): Koordiniert Block-Produktion
- **Engine API**: Moderne Schnittstelle für Konsens-Kommunikation
- **JWT-Authentifizierung**: Sichere RPC-Kommunikation

**Einsatzzwecke:**
- 🧪 Smart-Contract Entwicklung und Testing
- 📚 Blockchain-Architektur Lernen
- 🔬 Netzwerk-Simulationen
- ⛓️ Private Proof-of-Concept Implementierungen

---

## 💻 Systemanforderungen

### Minimum
- **OS**: Linux (Ubuntu 18.04+, Debian 10+, Arch, etc.)
- **RAM**: 2 GB
- **Disk**: 2 GB freier Speicherplatz
- **Prozessor**: x86_64 oder ARM64

### Empfohlen
- **RAM**: 4+ GB
- **Disk**: 4+ GB
- **CPU**: Moderner Multi-Core Prozessor

### Erforderliche Programme

```bash
✓ geth (Go Ethereum) 1.17.0+
✓ python3 3.7+
✓ pip3 oder venv
✓ curl oder wget
✓ jq (JSON Query Tool - optional aber empfohlen)
```

---

## 🔧 Installation

### Schritt 1: Geth installieren

**Auf Arch Linux / Manjaro:**
```bash
sudo pacman -S go-ethereum
```

**Auf Ubuntu / Debian:**
```bash
# PPA hinzufügen
sudo add-apt-repository ppa:ethereum/ethereum
sudo apt-get update
sudo apt-get install geth
```

**Auf anderen Linux-Distros:**
```bash
# Von offiziellen Binaries
wget https://gethstore.blob.core.windows.net/builds/geth-linux-amd64-latest.tar.gz
tar -xzf geth-linux-amd64-latest.tar.gz
sudo mv geth-linux-amd64-*/geth /usr/local/bin/
chmod +x /usr/local/bin/geth
```

**Verifizieren:**
```bash
geth version
```

---

### Schritt 2: Python und Abhängigkeiten installieren

**Python 3 ist normalerweise vorinstalliert, aber prüfe:**
```bash
python3 --version
pip3 --version
```

**Falls nicht vorhanden:**
```bash
# Arch Linux
sudo pacman -S python python-pip

# Ubuntu / Debian
sudo apt-get install python3 python3-pip python3-venv
```

---

### Schritt 3: requests-Paket installieren

**Option A: In virtualem Environment (empfohlen, kein sudo nötig):**
```bash
cd /path/to/private-blockchain
python3 -m venv .venv
source .venv/bin/activate
pip install requests
```

**Option B: Systemweit (Arch):**
```bash
sudo pacman -S python-requests
```

**Option C: Systemweit (Ubuntu/Debian):**
```bash
sudo apt-get install python3-requests
```

**Verifizieren:**
```bash
python3 -c "import requests; print('requests:', requests.__version__)"
```

---

### Schritt 4: Projekt klonen / herunterladen

```bash
# Falls du ein Git-Repo hast:
git clone https://github.com/dein-repo/private-blockchain.git
cd private-blockchain

# Oder navigiere zum bestehenden Verzeichnis:
cd /path/to/private-blockchain
```

---

### Schritt 5: Optional - jq installieren (für schönere JSON-Ausgabe)

```bash
# Arch Linux
sudo pacman -S jq

# Ubuntu / Debian
sudo apt-get install jq
```

---

## 🚀 Blockchain starten

### Schnellstart (Automatisch)

Wenn tmux installiert ist:
```bash
# tmux installieren
sudo pacman -S tmux  # Arch
sudo apt-get install tmux  # Ubuntu/Debian

# Dann starten:
cd /path/to/private-blockchain
source .venv/bin/activate  # Falls venv verwendet
./start-all.sh
```

---

### Manuelle Start-Schritte (ohne tmux)

Öffne **4 separate Terminal-Fenster/Tabs** und folge diesen Schritten:

#### Terminal 1: Beacon-Client starten

```bash
cd /path/to/private-blockchain
source .venv/bin/activate  # Falls venv verwendet
python3 beacon_client.py
```

**Erwartete Ausgabe:**
```
[BEACON] Beacon Client starting...
[BEACON] Engine API on port 3500
[BEACON] Authentication: JWT token required
[BEACON] Ready
```

---

#### Terminal 2: Validator 1 starten

```bash
cd /path/to/private-blockchain/validator1
source ../.venv/bin/activate  # Falls venv verwendet
bash start-validator-1.17.sh
```

**Erwartete Ausgabe:**
```
Starting Validator 1 (Port 8545)
SECURITY: JWT authentication enabled
...
INFO [...] Started P2P networking                   self=enode://...
```

---

#### Terminal 3: Validator 2 starten

```bash
cd /path/to/private-blockchain/validator2
source ../.venv/bin/activate  # Falls venv verwendet
bash start-validator-1.17.sh
```

**Erwartete Ausgabe:**
```
Starting Validator 2 (Port 8547)
SECURITY: JWT authentication enabled
...
INFO [...] Started P2P networking
```

---

#### Terminal 4: Peers verbinden (optional aber empfohlen)

```bash
cd /path/to/private-blockchain
source .venv/bin/activate
python3 setup_peers.py
```

**Erwartete Ausgabe:**
```
Connecting validators as peers...
Validator 1: Connected to 1 peer
Validator 2: Connected to 1 peer
✓ Network established
```

---

## 💬 Mit der Blockchain interagieren

### Methode 1: Geth JavaScript Console (Interaktiv)

Öffne ein neues Terminal und verbinde dich mit Validator 1:

```bash
geth attach http://127.0.0.1:8545
```

Du erhältst die `>` Eingabeaufforderung. Jetzt kannst du direkte Befehle eingeben:

```javascript
// ═══════════════════════════════════════════════════════════════
// GRUNDLEGENDE INFORMATIONEN
// ═══════════════════════════════════════════════════════════════

// 1. Aktuelle Block-Nummer
eth.blockNumber
// Output: 0, 1, 2, 3... (steigt alle 5 Sekunden)

// 2. Alle Konten auf diesem Node
eth.accounts
// Output: ["0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef", ...]

// 3. Chain ID
eth.chainId
// Output: 1515

// ═══════════════════════════════════════════════════════════════
// ACCOUNT INFORMATIONEN
// ═══════════════════════════════════════════════════════════════

// 4. Balance eines Kontos (in Wei)
eth.getBalance(eth.accounts[0])
// Output: 1000000000000000000000000

// 5. Balance in Ether
web3.fromWei(eth.getBalance(eth.accounts[0]), "ether")
// Output: 1000000

// ═══════════════════════════════════════════════════════════════
// NETZWERK INFORMATIONEN
// ═══════════════════════════════════════════════════════════════

// 6. Anzahl verbundener Peers
admin.peers.length
// Output: 1 (wenn beide Validatoren verbunden sind)

// 7. Alle Peers anschauen
admin.peers
// Output: [{ id: "...", name: "Geth/...", caps: [...], network: {...} }]

// 8. Netzwerk-ID
net.version
// Output: 1515

// ═══════════════════════════════════════════════════════════════
// BLOCK INFORMATIONEN
// ═══════════════════════════════════════════════════════════════

// 9. Aktuellen Block abrufen
eth.getBlock("latest")
// Output: { hash: "0x...", number: 5, timestamp: 1708876..., ... }

// 10. Genesis Block abrufen
eth.getBlock(0)
// Output: Genesis Block Informationen

// ═══════════════════════════════════════════════════════════════
// TRANSAKTIONEN
// ═══════════════════════════════════════════════════════════════

// 11. Konto freischalten (für Transaktionen)
personal.unlockAccount(eth.accounts[0], "validator1", 0)
// Output: true (wenn Passwort korrekt)

// 12. Transaktion senden
txHash = eth.sendTransaction({
  from: eth.accounts[0],
  to: eth.accounts[1],
  value: web3.toWei(1, "ether")
})
// Output: "0x1234567890abcdef..."

// 13. Transaktions-Receipt prüfen (nach ~5-10 Sekunden)
eth.getTransactionReceipt(txHash)
// Output: { transactionHash: "0x...", blockNumber: 6, status: "0x1" }

// ═══════════════════════════════════════════════════════════════
// BEENDEN
// ═══════════════════════════════════════════════════════════════

// Exit
exit
```

---

### Methode 2: curl / JSON-RPC (Für Skripte & Tests)

Öffne ein neues Terminal und verwende curl:

```bash
# ═════════════════════════════════════════════════════════════
# BLOCK INFORMATIONEN
# ═════════════════════════════════════════════════════════════

# Aktuelle Block-Nummer
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}' \
  http://127.0.0.1:8545 | jq .result

# Block-Details abrufen
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_getBlockByNumber","params":["latest",true],"id":1}' \
  http://127.0.0.1:8545 | jq .result

# ═════════════════════════════════════════════════════════════
# ACCOUNT INFORMATIONEN
# ═════════════════════════════════════════════════════════════

# Alle Konten
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_accounts","params":[],"id":1}' \
  http://127.0.0.1:8545 | jq .result

# Konto-Balance (in Wei)
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_getBalance","params":["0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef","latest"],"id":1}' \
  http://127.0.0.1:8545 | jq .result

# ═════════════════════════════════════════════════════════════
# NETZWERK INFORMATIONEN
# ═════════════════════════════════════════════════════════════

# Anzahl verbundener Peers
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"admin_peerCount","params":[],"id":1}' \
  http://127.0.0.1:8545 | jq .result

# Peer-Details
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"admin_peers","params":[],"id":1}' \
  http://127.0.0.1:8545 | jq .result
```

---

### Methode 3: Python-Skript mit web3.py

Erstelle eine Datei `interact.py`:

```python
#!/usr/bin/env python3
"""Interact with the private blockchain using web3.py"""

from web3 import Web3

# Verbinde mit Validator 1
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))

# Prüfe ob verbunden
print(f"Verbunden: {w3.is_connected()}")

# Block-Nummer
print(f"Block-Nummer: {w3.eth.block_number}")

# Alle Konten
print(f"Konten: {w3.eth.accounts}")

# Balance des ersten Kontos
account = w3.eth.accounts[0]
balance_wei = w3.eth.get_balance(account)
balance_eth = Web3.from_wei(balance_wei, 'ether')
print(f"Balance von {account}: {balance_eth} ETH")

# Peer-Info
peer_count = w3.net.peer_count
print(f"Verbundene Peers: {peer_count}")
```

Ausführen:
```bash
# Erst web3.py installieren
pip install web3

# Script ausführen
python3 interact.py
```

---

## 🐛 Troubleshooting

### Problem: "geth: command not found"

**Ursache:** Geth ist nicht installiert oder nicht im PATH

**Lösung:**
```bash
# Verifiziere Installation
which geth

# Falls nicht vorhanden, installiere es:
# Arch:
sudo pacman -S go-ethereum

# Ubuntu/Debian:
sudo apt-get install geth

# Oder manuell:
wget https://gethstore.blob.core.windows.net/builds/geth-linux-amd64-latest.tar.gz
tar -xzf geth-linux-amd64-latest.tar.gz
sudo mv geth-linux-amd64-*/geth /usr/local/bin/
geth version
```

---

### Problem: "Port 8545 already in use"

**Ursache:** Ein anderer Prozess nutzt bereits die Ports

**Lösung:**
```bash
# Finde den Prozess der den Port verwendet
lsof -i :8545

# Oder mit netstat
netstat -tulpn | grep 8545

# Prozess beenden (ersetze PID mit der Nummer)
kill -9 <PID>

# Oder alle geth-Prozesse beenden
pkill -9 geth
```

Dann starte die Blockchain neu.

---

### Problem: "AssertionError: genesisHash mismatch"

**Ursache:** Alte Blockchain-Daten sind mit neuem genesis.json nicht kompatibel

**Lösung:**
```bash
# Blockchain-Daten löschen
rm -rf validator1/data/geth/chaindata
rm -rf validator2/data/geth/chaindata

# Neu initialisieren
geth init --datadir ./validator1/data genesis.json
geth init --datadir ./validator2/data genesis.json

# Blockchain neu starten
./start-all.sh  # oder manuelle Schritte
```

---

### Problem: "requests module not found"

**Ursache:** Python-Paket `requests` ist nicht installiert

**Lösung - Option 1 (venv, empfohlen):**
```bash
source .venv/bin/activate
pip install requests
```

**Lösung - Option 2 (Arch Linux):**
```bash
sudo pacman -S python-requests
```

**Lösung - Option 3 (Ubuntu/Debian):**
```bash
sudo apt-get install python3-requests
```

---

### Problem: "Connection refused" bei geth attach

**Ursache:** Validator ist nicht erreichbar oder noch nicht gestartet

**Lösung:**
```bash
# Prüfe ob Validator läuft
ps aux | grep geth

# Prüfe ob Port offen ist
netstat -tulpn | grep 8545

# Warte 10-15 Sekunden nach Start und versuche erneut
sleep 15
geth attach http://127.0.0.1:8545

# Wenn immer noch nicht funktioniert, prüfe Logs:
tail -50 /tmp/validator1.log  # oder dein Log-Verzeichnis
```

---

### Problem: Validatoren verbinden sich nicht

**Ursache:** Peers sind nicht konfiguriert oder das setup_peers.py-Skript ist nicht gelaufen

**Lösung:**
```bash
# Führe peer-setup aus
cd /path/to/private-blockchain
python3 setup_peers.py

# Oder manuell in geth attach:
geth attach http://127.0.0.1:8545
> admin.peers  # sollte 1 Peer zeigen
```

---

## 📚 Weitere Ressourcen

### Offizielle Dokumentation
- [Geth Documentation](https://geth.ethereum.org/docs/)
- [Ethereum JSON-RPC Specification](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Clique Consensus (EIP-225)](https://eips.ethereum.org/EIPS/eip-225)

### In diesem Projekt
- [QUICKSTART.md](QUICKSTART.md) - Schnelle 5-Minuten Anleitung
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) - Technische Details
- [genesis.json](genesis.json) - Blockchain-Konfiguration
- [API.md](API.md) - JSON-RPC API Referenz

### Community
- [Ethereum StackExchange](https://ethereum.stackexchange.com)
- [Go-Ethereum GitHub](https://github.com/ethereum/go-ethereum)
- [Ethereum Discord](https://discord.gg/ethereum)

---

## 📞 Support

Wenn du Probleme hast:

1. **Prüfe die Logs:**
   ```bash
   tail -100 /path/to/validator/logs.txt
   ```

2. **Starte alles neu:**
   ```bash
   pkill -9 geth
   pkill -9 python3
   sleep 2
   ./start-all.sh
   ```

3. **Lese die Troubleshooting-Sektion** (oben)

4. **Konsultiere die Hauptdokumentation:**
   - [README_COMPLETE.md](README_COMPLETE.md)
   - [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md)

---

## 🎉 Häufig gestellte Fragen

### Wie lange dauert es, bis die Blockchain startet?
**~10-15 Sekunden.** Warte nach dem Start dieser Zeit, bevor du die geth-Konsole öffnest.

### Kann ich Transaktionen senden?
**Ja!** Siehe Abschnitt "[Mit der Blockchain interagieren](#mit-der-blockchain-interagieren)" für Transaktions-Beispiele.

### Kann ich Smart Contracts deployen?
**Ja!** Du kannst Solidity-Smart-Contracts mit Truffle, Hardhat oder web3.py kompilieren und deployen.

### Ist die Blockchain privat?
**Ja!** Sie läuft nur lokal auf 127.0.0.1 und ist nicht mit dem öffentlichen Ethereum-Netz verbunden.

### Kann ich die Block-Zeit ändern?
**Ja!** Ändere `"clique.period"` in [genesis.json](genesis.json) und initialisiere neu (siehe Troubleshooting).

---

**Happy Hacking! 🚀**

