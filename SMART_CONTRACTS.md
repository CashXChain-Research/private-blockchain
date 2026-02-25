# 🤖 Smart Contracts - Level 2

Willkommen zu **Level 2**! Hier lernst du, Smart Contracts zu deployen und nutzen.

## 📖 Inhaltsverzeichnis

1. [Was sind Smart Contracts?](#was-sind-smart-contracts)
2. [Die 3 Demo-Contracts](#die-3-demo-contracts)
3. [Contracts deployen](#contracts-deployen)
4. [Contracts aufrufen](#contracts-aufrufen)
5. [Beispiele](#beispiele)
6. [Troubleshooting](#troubleshooting)

---

## 🤖 Was sind Smart Contracts?

Ein **Smart Contract** ist ein Programm auf der Blockchain. Denk dir es als einen Automat:

```
┌─────────────────────────────────────────┐
│         SMART CONTRACT                  │
├─────────────────────────────────────────┤
│ 📊 SPEICHER (Daten):                    │
│    - counter = 5                        │
│    - owner = 0x123...                   │
│    - message = "Hello"                  │
├─────────────────────────────────────────┤
│ 🔧 FUNKTIONEN (Aktionen):              │
│    - increment() → count+1              │
│    - setMessage(text) → message=text    │
│    - reset() → count=0                  │
├─────────────────────────────────────────┤
│ 🛡️  REGELN (Sicherheit):                │
│    - Nur Owner kann resetten            │
│    - Message max 100 Zeichen            │
│    - Count kann nicht negativ sein      │
└─────────────────────────────────────────┘
```

### Wichtige Konzepte:

| Konzept | Erklärung | Beispiel |
|---------|-----------|----------|
| **State** | Daten die gespeichert werden | `uint256 count = 0` |
| **Function** | Aktion die man ausführen kann | `increment()` |
| **Event** | Log einer wichtigen Aktion | `emit Incremented(5)` |
| **Require** | Sicherheitsregel | `require(count > 0)` |
| **View** | Nur lesen, kein Gas kosten | `getCount() view` |
| **Payable** | Kann Ether empfangen | `deposit() payable` |

---

## 🎯 Die 3 Demo-Contracts

### 1️⃣ Counter Contract

**Was macht es?**
- Speichert eine Zahl
- Kann erhöhen (+1) oder senken (-1)
- Nur Owner kann auf 0 zurücksetzen

**Solidity Code:**
```solidity
contract Counter {
    uint256 public count = 0;
    address public owner;
    
    constructor() {
        owner = msg.sender;
    }
    
    function increment() public {
        count++;
    }
    
    function decrement() public {
        require(count > 0, "Cannot go below 0");
        count--;
    }
    
    function reset() public {
        require(msg.sender == owner, "Only owner");
        count = 0;
    }
    
    function getCount() public view returns (uint256) {
        return count;
    }
}
```

**Praktisches Beispiel:**
```
Initialer State: count = 0

Funktion: increment()
Nach Call: count = 1

Funktion: increment()
Nach Call: count = 2

Funktion: decrement()
Nach Call: count = 1

Funktion: reset() (nur wenn du Owner bist)
Nach Call: count = 0
```

---

### 2️⃣ HelloWorld Contract

**Was macht es?**
- Speichert einen Text (Message)
- Jeder kann die Message ändern
- Trackt wer die Message zuletzt geändert hat

**Solidity Code:**
```solidity
contract HelloWorld {
    string public message = "Hello Blockchain!";
    address public lastModifier;
    uint256 public modificationCount = 0;
    
    function setMessage(string memory newMessage) public {
        require(bytes(newMessage).length > 0, "Cannot be empty");
        require(bytes(newMessage).length <= 100, "Too long");
        
        message = newMessage;
        lastModifier = msg.sender;
        modificationCount++;
    }
    
    function getMessage() public view returns (string memory) {
        return message;
    }
}
```

**Praktisches Beispiel:**
```
Initial: message = "Hello Blockchain!"

Call: setMessage("Guten Tag")
Nach Call: 
  - message = "Guten Tag"
  - lastModifier = 0x7eA65...
  - modificationCount = 1

Call: setMessage("Hallo Welt")
Nach Call:
  - message = "Hallo Welt"
  - modificationCount = 2
```

---

### 3️⃣ SimpleBank Contract

**Was macht es?**
- Benutzer können Ether einzahlen
- Benutzer können Ether abheben
- Blockchain trackt wer wieviel hat

**Solidity Code:**
```solidity
contract SimpleBank {
    mapping(address => uint256) public balances;
    address public owner;
    uint256 public totalDeposits = 0;
    
    constructor() {
        owner = msg.sender;
    }
    
    function deposit() public payable {
        require(msg.value > 0, "Must deposit something");
        balances[msg.sender] += msg.value;
        totalDeposits += msg.value;
    }
    
    function withdraw(uint256 amount) public {
        require(amount > 0, "Must withdraw something");
        require(balances[msg.sender] >= amount, "Insufficient funds");
        
        balances[msg.sender] -= amount;
        totalDeposits -= amount;
        payable(msg.sender).transfer(amount);
    }
    
    function getBalance(address user) public view returns (uint256) {
        return balances[user];
    }
}
```

**Praktisches Beispiel:**
```
Initial: balances[0x123] = 0

Call: deposit() mit 10 ETH
Nach Call:
  - balances[0x123] = 10 ETH
  - totalDeposits = 10 ETH

Call: withdraw(3 ETH)
Nach Call:
  - balances[0x123] = 7 ETH
  - totalDeposits = 7 ETH
  - User hat 3 ETH erhalten
```

---

## 🚀 Contracts deployen

### Methode 1: Interactive CLI (Empfohlen für Anfänger)

**Terminal 1: Blockchain läuft**
```bash
./start-all.sh
```

**Terminal 2: Deploy-Script starten**
```bash
cd /path/to/private-blockchain
source .venv/bin/activate
python3 deploy_contract.py
```

**Interaktives Menü:**
```
⛓️  SMART CONTRACT DEPLOYMENT TOOL
============================================================

Available contracts:
  1. Counter - Simple counter (increment/decrement)
  2. HelloWorld - Message storage
  3. SimpleBank - Deposit/Withdraw bank

Select contract to deploy (1-3, or 'q' to quit): 1

🔗 Connecting to blockchain...
✓ Connected to http://127.0.0.1:8545
  Block: 42
  Chain ID: 1515

👤 Available accounts: 2
   [0] 0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef (1000000.0000 ETH)
   [1] 0xabcd1234... (0.0000 ETH)

Select deployer account (0-1): 0
Enter password for account 0x7eA65...: validator1

============================================================
🚀 Deploying Contract: Counter
============================================================
Deployer: 0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef
Network: http://127.0.0.1:8545

📝 Unlocking account...
✓ Account unlocked

📦 Creating contract factory...

🔨 Building deployment transaction...

📤 Sending transaction...
✓ TX Hash: 0x1234567890abcdef...

⏳ Waiting for confirmation (this may take 10-20 seconds)...

============================================================
✅ DEPLOYMENT SUCCESSFUL!
============================================================
Contract Name:    Counter
Contract Address: 0x1234567890abcdef1234567890abcdef12345678
TX Hash:          0x1234567890abcdef1234567890abcdef1234567890abcdef...
Block Number:     43
Gas Used:         123456
============================================================

💾 Contract saved to deployed_contracts.json
```

### Output: `deployed_contracts.json`

Nach erfolgreicher Deployment wird eine JSON-Datei erstellt:

```json
[
  {
    "name": "Counter",
    "address": "0x1234567890abcdef1234567890abcdef12345678",
    "abi": [...],
    "tx_hash": "0x...",
    "block": 43
  }
]
```

**Diese Adresse brauchst du um den Contract zu nutzen!**

---

## 📞 Contracts aufrufen

Nachdem du einen Contract deployed hast, kannst du ihn nutzen.

### Mit geth Konsole

```bash
geth attach http://127.0.0.1:8545
```

Dann in der Konsole:

```javascript
// ═══════════════════════════════════════════════════════════════
// COUNTER CONTRACT AUFRUFEN
// ═══════════════════════════════════════════════════════════════

// ABI des Contracts (auch in deployed_contracts.json)
var counterABI = [
  {"inputs":[],"name":"count","outputs":[{"type":"uint256"}],"type":"function","stateMutability":"view"},
  {"inputs":[],"name":"increment","outputs":[],"type":"function","stateMutability":"nonpayable"},
  {"inputs":[],"name":"getCount","outputs":[{"type":"uint256"}],"type":"function","stateMutability":"view"},
  {"inputs":[],"name":"reset","outputs":[],"type":"function","stateMutability":"nonpayable"}
]

// Contract Address (von deployment)
var counterAddress = "0x1234567890abcdef1234567890abcdef12345678"

// Contract Objekt erstellen
var counter = web3.eth.contract(counterABI).at(counterAddress)

// ═══════════════════════════════════════════════════════════════
// LESEN (View Functions - kostenlos!)
// ═══════════════════════════════════════════════════════════════

// Aktuelle Count lesen
counter.getCount()
// Output: 0

counter.count()
// Output: 0

// ═══════════════════════════════════════════════════════════════
// SCHREIBEN (State Changing - kostet Gas!)
// ═══════════════════════════════════════════════════════════════

// Account freischalten
personal.unlockAccount(eth.accounts[0], "validator1", 300)

// Increment aufrufen
counter.increment({from: eth.accounts[0], gas: 100000})
// Output: "0x..."

// 5-10 Sekunden warten, dann:
counter.getCount()
// Output: 1 ✓

// Nochmal increment
counter.increment({from: eth.accounts[0], gas: 100000})
counter.getCount()
// Output: 2 ✓

// Reset (nur wenn du Owner bist)
counter.reset({from: eth.accounts[0], gas: 100000})
counter.getCount()
// Output: 0 ✓
```

### Mit curl / JSON-RPC

```bash
# Contract State lesen (Call)
curl -X POST -H "Content-Type: application/json" \
  --data '{
    "jsonrpc":"2.0",
    "method":"eth_call",
    "params":[{
      "to":"0x1234567890abcdef1234567890abcdef12345678",
      "data":"0xa87d42cc"
    },"latest"],
    "id":1
  }' http://127.0.0.1:8545

# Output: 0x... (Codiert, deshalb nicht direkt lesbar)
```

---

## 💡 Praktische Beispiele

### Beispiel 1: Counter benutzen

```javascript
// Setup
var counterABI = [...]  // Von ABI kopieren
var counter = web3.eth.contract(counterABI).at("0x...")
personal.unlockAccount(eth.accounts[0], "validator1", 300)

// 1. Startwert lesen
console.log("Start count:", counter.getCount())

// 2. 3x increment
for(let i=0; i<3; i++) {
  counter.increment({from: eth.accounts[0], gas: 100000})
  console.log("Incremented, count:", counter.getCount())
}

// 3. 1x decrement
counter.decrement({from: eth.accounts[0], gas: 100000})
console.log("Decremented, count:", counter.getCount())

// 4. Reset
counter.reset({from: eth.accounts[0], gas: 100000})
console.log("Reset, count:", counter.getCount())
```

---

### Beispiel 2: HelloWorld Contract

```javascript
// Setup
var helloABI = [...]
var hello = web3.eth.contract(helloABI).at("0x...")
personal.unlockAccount(eth.accounts[0], "validator1", 300)

// 1. Default Message lesen
console.log(hello.getMessage())
// Output: "Hello Blockchain!"

// 2. Message ändern
hello.setMessage("Guten Tag!", {from: eth.accounts[0], gas: 100000})

// 3. Neue Message lesen
console.log(hello.getMessage())
// Output: "Guten Tag!"

// 4. Wer hat zuletzt geändert?
console.log(hello.lastModifier())
// Output: "0x7eA65..."

// 5. Wie oft wurde geändert?
console.log(hello.modificationCount())
// Output: 1
```

---

### Beispiel 3: SimpleBank verwenden

```javascript
// Setup
var bankABI = [...]
var bank = web3.eth.contract(bankABI).at("0x...")
personal.unlockAccount(eth.accounts[0], "validator1", 300)

// 1. 10 Ether einzahlen
bank.deposit({
  from: eth.accounts[0],
  value: web3.toWei(10, "ether"),
  gas: 100000
})

// 2. Balance prüfen
balance = bank.getBalance(eth.accounts[0])
web3.fromWei(balance, "ether")
// Output: 10

// 3. 3 Ether abheben
bank.withdraw(web3.toWei(3, "ether"), {
  from: eth.accounts[0],
  gas: 100000
})

// 4. Neue Balance prüfen
balance = bank.getBalance(eth.accounts[0])
web3.fromWei(balance, "ether")
// Output: 7

// 5. Total Deposits prüfen
total = bank.totalDeposits()
web3.fromWei(total, "ether")
// Output: 7
```

---

## 🐛 Troubleshooting

### Problem: "Contract not found"

**Ursache:** Falsche Contract-Adresse

**Lösung:**
```bash
# Prüfe deployed_contracts.json
cat deployed_contracts.json

# Kopiere die korrekte Adresse
```

---

### Problem: "No code at address"

**Ursache:** Contract wurde nicht korrekt deployed

**Lösung:**
```bash
# 1. Deploy erneut versuchen
python3 deploy_contract.py

# 2. Validatoren laufen?
ps aux | grep geth

# 3. Blockchain-Status prüfen
curl -s -X POST -H "Content-Type: application/json" \
  --data '{"jsonrpc":"2.0","method":"eth_blockNumber","params":[],"id":1}' \
  http://127.0.0.1:8545
```

---

### Problem: "Only owner can reset"

**Ursache:** Du rufst mit dem falschen Account auf

**Lösung:**
```javascript
// Counter wurde deployed von Account 0
var deployer = eth.accounts[0]

// reset() aufrufen mit deployer
counter.reset({from: deployer, gas: 100000})
```

---

### Problem: "Insufficient funds"

**Ursache:** Zu wenig Ether im Account

**Lösung:**
```javascript
// Balance prüfen
web3.fromWei(eth.getBalance(eth.accounts[0]), "ether")

// Wenn 0: Genesis hat wahrscheinlich nicht genug Geld
// Bearbeite genesis.json und initalisiere neu
```

---

## 🎓 Nächste Schritte

Nach Level 2 (Smart Contracts) kannst du:

1. **Token erstellen** (ERC-20)
2. **NFTs bauen** (ERC-721)
3. **DAOs** (Dezentrale Organisationen)
4. **DeFi Protokolle** simulieren

**Level 3 kommt bald!** 🚀

---

## 📚 Ressourcen

- [Solidity Dokumentation](https://docs.soliditylang.org/)
- [Ethereum Smart Contract Patterns](https://ethereum.org/en/developers/docs/smart-contracts/)
- [OpenZeppelin Contracts (Standard Library)](https://github.com/OpenZeppelin/openzeppelin-contracts)
- [Remix IDE](https://remix.ethereum.org/) - Browser-basierter Solidity Editor

---

**Viel Spaß beim Deployen!** 🤖⛓️

