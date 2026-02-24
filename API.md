# 📡 JSON-RPC API Referenz

Vollständige Dokumentation aller verfügbaren JSON-RPC Methods für die Private Ethereum Blockchain.

- **Validator 1 RPC:** `http://127.0.0.1:8545`
- **Validator 2 RPC:** `http://127.0.0.1:8547`

---

## 📋 Kategorien

1. [Web3 Methods](#web3-methods) - Utility-Funktionen
2. [Eth Methods](#eth-methods) - Blockchain-Zugriff
3. [Admin Methods](#admin-methods) - Node-Verwaltung
4. [Miner Methods](#miner-methods) - Block-Produktion
5. [Debug Methods](#debug-methods) - Debugging

---

## web3 Methods

### web3_clientVersion
Gibt die aktuelle Geth-Version zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"web3_clientVersion","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "Geth/v1.17.0-stable/windows-amd64/go1.25.1"
}
```

---

### web3_sha3
Hashes einen String mit Keccak-256.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"web3_sha3","params":["0x68656c6c6f20776f726c64"],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0x47173285a8d7341e5e972fc677286384f802f8ef42a5ec5f03bbfa254cb01fad"
}
```

---

## eth Methods

### eth_blockNumber
Gibt die aktuelle Block-Höhe zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0xa"  // 10 in Decimal
}
```

---

### eth_syncing
Zeigt Synchronisierungs-Status.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_syncing","params":[],"id":1}'
```

**Response (synced):**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": false  // false = vollständig synchronisiert
}
```

---

### eth_gasPrice
Gibt den aktuellen Gas-Preis zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_gasPrice","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0x1"  // 1 Wei
}
```

---

### eth_getBalance
Gibt das Kontostand eines Accounts zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBalance","params":["0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef","latest"],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0xd3c21bcecceda1000000"  // Wei (1000 ETH im Genesis)
}
```

**Parameters:**
- `address` (string): Ethereum-Adresse
- `blockNumber` (string): "latest", "pending", "earliest", oder Hex-Block-Nummer

---

### eth_getBlockByNumber
Gibt Block-Details zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBlockByNumber","params":["0x0",true],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "number": "0x0",
    "hash": "0x...",
    "timestamp": "0x65d4d3f3",
    "miner": "0x...",
    "gasUsed": "0x0",
    "gasLimit": "0x7a1200",
    "transactions": []
  }
}
```

**Parameters:**
- `blockNumber` (string): Hex-Nummer oder "latest"
- `fullTx` (boolean): true = Transaktionen detailliert, false = nur TxHashes

---

### eth_getBlockByHash
Gibt Block-Details nach Hash zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBlockByHash","params":["0x...",true],"id":1}'
```

---

### eth_getTransactionByHash
Gibt Transaktions-Details zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getTransactionByHash","params":["0x..."],"id":1}'
```

---

### eth_getTransactionReceipt
Gibt Transaktions-Bestätigung zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getTransactionReceipt","params":["0x..."],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "transactionHash": "0x...",
    "blockNumber": "0x5",
    "gasUsed": "0x5208",
    "status": "0x1",  // 0x1 = erfolgreich
    "contractAddress": null
  }
}
```

---

### eth_sendTransaction
Sendet eine Transaktion.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc":"2.0",
    "method":"eth_sendTransaction",
    "params":[{
      "from":"0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
      "to":"0xc15E38Ab4D201dCB9f6876387F8252675D28Be77",
      "value":"0x1000000000000000",
      "gas":"0x5208",
      "gasPrice":"0x1"
    }],
    "id":1
  }'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0xabcd..."  // Transaction Hash
}
```

**Parameters:**
- `from` (string): Sender-Adresse
- `to` (string): Empfänger-Adresse
- `value` (string): Betrag in Wei
- `gas` (string): Gas Limit
- `gasPrice` (string): Gas Price in Wei
- `data` (string, optional): Contract Data (Hex)

---

### eth_call
Ruft eine Funktion ohne Zustandsänderung auf (Lesen).

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc":"2.0",
    "method":"eth_call",
    "params":[{
      "from":"0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef",
      "to":"0x...",
      "data":"0x..."
    },"latest"],
    "id":1
  }'
```

---

## admin Methods

### admin_nodeInfo
Gibt Knoten-Informationen zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_nodeInfo","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "enode": "enode://a023a1a6e...@127.0.0.1:30303?discport=0",
    "id": "a023a1a6e...",
    "ip": "127.0.0.1",
    "ports": {
      "discovery": 0,
      "listener": 30303
    }
  }
}
```

---

### admin_peers
Liefert alle verbundenen Peers auf.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_peers","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": [
    {
      "enode": "enode://...",
      "id": "...",
      "name": "Geth/v1.17.0/...",
      "ip": "127.0.0.1"
    }
  ]
}
```

---

### admin_addPeer
Verbindet einen neuen Peer.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_addPeer","params":["enode://...@127.0.0.1:30303"],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": true
}
```

---

### admin_peerCount
Gibt die Anzahl verbundener Peers zurück.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_peerCount","params":[],"id":1}'
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": "0x1"  // 1 Peer
}
```

---

## miner Methods

### miner_start
Startet den Block-Producer.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"miner_start","params":[],"id":1}'
```

---

### miner_stop
Stoppt den Block-Producer.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"miner_stop","params":[],"id":1}'
```

---

## debug Methods

### debug_traceTransaction
Traced eine Transaktion.

```bash
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"debug_traceTransaction","params":["0x..."],"id":1}'
```

---

## ℹ️ Häufig verwendete Kombinationen

### "Ich will eine Transaktion senden"

```bash
# 1. Kontostand prüfen
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBalance","params":["0x...","latest"],"id":1}'

# 2. Gas-Preis erfragen
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_gasPrice","params":[],"id":1}'

# 3. Transaktion senden
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc":"2.0",
    "method":"eth_sendTransaction",
    "params":[{"from":"0x...","to":"0x...","value":"0x1000000000000000","gas":"0x5208","gasPrice":"0x1"}],
    "id":1
  }'

# 4. Transaktion bestätigen
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getTransactionReceipt","params":["0x..."],"id":1}'
```

---

### "Ich will Blöcke überwachen"

```bash
# Block-Höhe abrufen
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}'

# Block-Details abrufen
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getBlockByNumber","params":["0x5",true],"id":1}'
```

---

### "Ich will Netzwerk-Status prüfen"

```bash
# Sync-Status
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_syncing","params":[],"id":1}'

# Peers
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_peerCount","params":[],"id":1}'

# Node-Info
curl -X POST http://127.0.0.1:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"admin_nodeInfo","params":[],"id":1}'
```

---

## 🔑 Wichtige Adressen

- **Validator 1**: `0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef`
- **Validator 2**: `0xc15E38Ab4D201dCB9f6876387F8252675D28Be77`

---

## 💡 Tipps

- Alle hexadecimalen Werte (außer Adressen) müssen mit `0x` beginnen
- Wei = kleinste ETH-Einheit (1 ETH = 10^18 Wei)
- Gas Limit standard = `0x5208` (21000 Decimal)

---

**Weitere Infos**: [Ethereum JSON-RPC Spec](https://eth.wiki/json-rpc/API)
