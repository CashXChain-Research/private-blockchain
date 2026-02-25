# 🚀 Level 3 & 4: Tokens & Governance

## Übersicht

### Level 3: ERC-20 Tokens
Eine standardisierte Weise um deine eigenen Kryptowährungen zu erstellen. ERC-20 ist der **Standard** den alle Token folgen (wie Bitcoin, Ethereum Tokens, etc.).

### Level 4: Voting DAO
Eine dezentralisierte Abstimmungsorganisation. Mit einem DAO können **Token-Halter** gemeinsam über Entscheidungen abstimmen.

---

## 📚 Konzepte erklärt

### Was ist ERC-20?

```
┌─────────────────────────────────────┐
│         ERC-20 Token               │
├─────────────────────────────────────┤
│ 1 Token = 1 Stimmrecht             │
│ 1 Token = 1 Vermögensanteil        │
│ 1 Token = Handelbare Währung       │
└─────────────────────────────────────┘

Standardfunktionen:
├─ transfer()        → Token versenden
├─ approve()         → Erlaubnis geben
├─ transferFrom()    → Mit Genehmigung versenden
├─ balanceOf()       → Kontostand prüfen
├─ totalSupply()     → Gesamtmenge
└─ allowance()       → Erlaubte Menge
```

**Analogie:** ERC-20 ist wie der ISO-Standard für Container im Schifffahrtshandel. Alle Container sind gleich, alle funktionieren mit den gleichen Geräten.

### Was ist ein DAO?

```
DAO = Dezentrale Autonome Organisation

Traditionelle Org:     CEO → Entscheidungen
DAO:                   Token-Halter → Abstimmung → Entscheidung

Beispiel Abstimmungsprozess:
1. Person mit 100 Tokens erstellt Proposal: "Kaufen wir Bitcoin?"
2. Alle Token-Halter können abstimmen (1 Token = 1 Stimme)
3. Nach 7 Tagen wird Ergebnis gezählt
4. Wenn Mehrheit "JA": Proposal wird ausgeführt
```

---

## 🔧 Level 3: MyToken (ERC-20)

### Token Charakteristiken

```javascript
Name:        "My Crypto Token"
Symbol:      "MCT"
Dezimalen:   18 (1 Token = 10^18 units)
Menge:       1.000.000 MCT
```

### Kernfunktionen

#### 1. **transfer()** - Token versenden
```solidity
function transfer(address to, uint256 value) public returns (bool)
```

**Was passiert:**
- Dein Balance wird um `value` reduziert
- Empfänger Balance wird um `value` erhöht
- Event `Transfer` wird emittiert

**Beispiel:**
```bash
# Sender hat 1000 Token
# Möchte 100 an Alice senden
transfer(alice_address, 100 * 10^18)

# Nach Transaktion:
# Sender: 900 Token
# Alice: 100 Token
```

#### 2. **approve()** - Genehmigung geben
```solidity
function approve(address spender, uint256 value) public returns (bool)
```

**Use Case:** Du möchtest dass ein Smart Contract für dich Token versenden darf

```bash
# Gib DAO Vertrag Erlaubnis
# 1000 MCT zu versenden
approve(dao_address, 1000 * 10^18)

# DAO darf jetzt bis zu 1000 Tokens nutzen
```

#### 3. **transferFrom()** - Mit Genehmigung versenden
```solidity
function transferFrom(address from, address to, uint256 value) public returns (bool)
```

**Ablauf:**
1. Owner ruft `approve(spender, amount)` auf
2. Spender ruft `transferFrom(owner, recipient, amount)` auf
3. System prüft ob genug Genehmigung vorhanden
4. Token werden übertragen

#### 4. **mint()** - Neue Token erstellen
```solidity
function mint(address to, uint256 value) public returns (bool)
```

⚠️ **Nur Owner darf minten!**

**Beispiel:**
```bash
# Owner erstellt 1000 neue Token für Alice
mint(alice_address, 1000 * 10^18)

# Token Supply wächst um 1000
# Alice erhält 1000 neue Token
```

#### 5. **burn()** - Token vernichten
```solidity
function burn(uint256 value) public returns (bool)
```

**Warum?** Um die Tokenanzahl zu reduzieren (Deflation)

```bash
# Ich vernichte 500 meiner Token
burn(500 * 10^18)

# Mein Balance: -500
# Total Supply: -500
```

---

## 📝 Level 3 Beispiel: MyToken Verwenden

### Schritt 1: Token deployen

```bash
cd /home/korbi/Dokumente/private-blockchain
python3 deploy_contract_extended.py
```

```
⛓️  SMART CONTRACT DEPLOYMENT TOOL
1. Counter
2. HelloWorld
3. SimpleBank
4. MyToken ← Wähle 4
5. SimpleDAO
```

**Output:**
```
✅ DEPLOYMENT SUCCESSFUL!
Contract:  MyToken
Address:   0x1234567890abcdef...
```

**MERKE DIR DIE ADDRESS! Z.B. `MCT_ADDRESS=0x1234...`**

### Schritt 2: Mit Token interagieren (geth console)

```bash
# Starte geth console mit Validator1
geth attach http://127.0.0.1:8545

# In Console:
```

```javascript
// Contract ABI (vereinfacht)
const abi = [
  {"constant": true, "inputs": [], "name": "totalSupply", "outputs": [{"type": "uint256"}]},
  {"constant": true, "inputs": [{"name": "account", "type": "address"}], "name": "balanceOf", "outputs": [{"type": "uint256"}]},
  {"constant": false, "inputs": [{"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "transfer", "outputs": [{"type": "bool"}]},
];

// Token Vertrag laden
const MCT_ADDRESS = "0x1234567890abcdef..."; // Deine Address!
const token = eth.contract(abi).at(MCT_ADDRESS);

// 1️⃣ Total Supply prüfen
token.totalSupply()
// Output: 1000000000000000000000000 (1M mit 18 Dezimalen)

// 2️⃣ Dein Balance
web3.fromWei(token.balanceOf(eth.accounts[0]))
// Output: 1000000 (1 Million Token)

// 3️⃣ Token an Account 2 versenden
personal.unlockAccount(eth.accounts[0], "password", 300)
token.transfer(eth.accounts[1], web3.toWei(100))
// Sendet 100 Token an Account 2

// 4️⃣ Neuer Balance prüfen
web3.fromWei(token.balanceOf(eth.accounts[0]))
// Output: 999900 (900k bleibt)

web3.fromWei(token.balanceOf(eth.accounts[1]))
// Output: 100
```

### Schritt 3: Mit Python Web3 interagieren

```python
from web3 import Web3

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# Contract laden
mct_address = "0x1234567890abcdef..."
abi = [...]  # siehe oben

token_contract = w3.eth.contract(address=mct_address, abi=abi)

# Total Supply
total = token_contract.functions.totalSupply().call()
print(f"Total Supply: {w3.from_wei(total, 'ether')} MCT")

# Balance of Account 0
balance = token_contract.functions.balanceOf(w3.eth.accounts[0]).call()
print(f"Balance: {w3.from_wei(balance, 'ether')} MCT")

# Transfer 50 Token
account0 = w3.eth.accounts[0]
account1 = w3.eth.accounts[1]
password = "your_password"

# Unlock
w3.geth.personal.unlock_account(account0, password, 300)

# Build transaction
tx = token_contract.functions.transfer(
    account1,
    w3.to_wei(50, 'ether')
).build_transaction({
    'from': account0,
    'gas': 100000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})

# Send
tx_hash = w3.eth.send_transaction(tx)
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print(f"✓ Transferred! TX: {tx_hash.hex()}")
```

---

## ⚖️ Level 4: SimpleDAO (Voting DAO)

### DAO Konzept

```
User mit Token kann:
├─ createProposal()  → Proposal erstellen (braucht 100+ Token)
├─ vote()            → Abstimmen (1 Token = 1 Stimme)
└─ getVotingResult() → Ergebnis sehen

Voting Periode: 7 Tage (604800 Sekunden)
Status: "Active" → "Passed" oder "Failed"
```

### Wichtige Funktionen

#### 1. **createProposal()** - Proposal erstellen
```solidity
function createProposal(string memory _title, string memory _description) 
  public returns (uint256)
```

**Requirements:**
- Nur Accounts mit 100+ Token
- Title muss >0 Länge sein
- Description muss >0 Länge sein

**Gibt zurück:** Proposal ID (0, 1, 2, ...)

**Beispiel:**
```bash
createProposal(
  "Sollten wir Bitcoin kaufen?",
  "Vorschlag: 1 BTC für Treasury kaufen"
)
# Gibt zurück: 0 (erste Proposal ID)
```

#### 2. **vote()** - Abstimmen
```solidity
function vote(uint256 _proposalId, bool _support) public
```

**Parameters:**
- `_proposalId`: Welche Proposal (z.B. 0)
- `_support`: true = JA abstimmen, false = NEIN

**Requirements:**
- Voting muss noch aktiv sein
- Darf nicht zweimal abstimmen
- Muss mindestens 1 Token haben

**Voting Power:** Dein Token-Balance = deine Stimmanzahl

**Beispiel:**
```bash
# Abstimmen mit JA
vote(0, true)
# Du hast 100 Token → 100 Ja-Stimmen

# Anderer User mit 50 Token stimmt NEIN
vote(0, false)
# 50 Nein-Stimmen
```

#### 3. **finalizeProposal()** - Ergebnis berechnen
```solidity
function finalizeProposal(uint256 _proposalId) public
```

**Was passiert:**
- Prüft dass Voting vorbei ist (7 Tage)
- Vergleicht Ja vs Nein Stimmen
- Setzt Status zu "Passed" oder "Failed"

**Beispiel:**
```bash
# Nach 7 Tagen:
finalizeProposal(0)

# System prüft:
# Ja: 150 Stimmen
# Nein: 50 Stimmen
# → Status wird zu "Passed" ✓
```

#### 4. **getVotingResult()** - Prozentsätze sehen
```solidity
function getVotingResult(uint256 _proposalId) 
  public view returns (uint256 percentYes, uint256 percentNo, uint256 totalVotes)
```

**Gibt zurück:**
- Prozent Ja-Stimmen
- Prozent Nein-Stimmen
- Gesamt Stimmen

**Beispiel:**
```
Ja Stimmen: 150
Nein Stimmen: 50
Total: 200

percentYes = (150 * 100) / 200 = 75%
percentNo = (50 * 100) / 200 = 25%
totalVotes = 200
```

---

## 🔗 Level 4 Beispiel: DAO verwenden

### Schritt 1: MyToken + DAO deployen

```bash
# 1️⃣ Erst MyToken deployen (siehe Level 3)
python3 deploy_contract_extended.py
# Wähle: 4 (MyToken)
# MERKE: 0x1234567890abcdef... ← MCT_ADDRESS

# 2️⃣ Dann SimpleDAO deployen
python3 deploy_contract_extended.py
# Wähle: 5 (SimpleDAO)
# Input: 0x1234567890abcdef... ← MCT_ADDRESS eintragen!
# MERKE: 0xabcdef1234567890... ← DAO_ADDRESS
```

### Schritt 2: Mit geth console interagieren

```javascript
// DAO ABI (vereinfacht)
const daoABI = [
  {"constant": false, "inputs": [{"name": "_title", "type": "string"}, {"name": "_description", "type": "string"}], "name": "createProposal", "outputs": [{"type": "uint256"}]},
  {"constant": false, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_support", "type": "bool"}], "name": "vote", "outputs": []},
  {"constant": false, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "finalizeProposal", "outputs": []},
  {"constant": true, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getProposal", "outputs": [...]},
  {"constant": true, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getVotingResult", "outputs": [...]},
];

// 1️⃣ DAO laden
const DAO_ADDRESS = "0xabcdef1234567890...";
const dao = eth.contract(daoABI).at(DAO_ADDRESS);

// 2️⃣ Proposal erstellen (ACCOUNT 0 mit 1M Token)
personal.unlockAccount(eth.accounts[0], "password", 300);
dao.createProposal(
  "Sollten wir auf Ethereum Layer 2 gehen?",
  "Proposal: Migrieren zu Arbitrum für schnellere TX"
);
// Output: 0 (Proposal ID)

// 3️⃣ Abstimmen mit ACCOUNT 0 (JA)
dao.vote(0, true);  // JA mit 1M Token Stimmkraft!

// 4️⃣ Mit ACCOUNT 1 abstimmen
personal.unlockAccount(eth.accounts[1], "password", 300);
dao.vote(0, false); // NEIN mit 0 Token (hat noch keine!)

// 5️⃣ Voting Result sehen (WÄHREND Voting aktiv)
const [yesPercent, noPercent, totalVotes] = dao.getVotingResult(0);
console.log(`Ja: ${yesPercent}% | Nein: ${noPercent}% | Total: ${totalVotes}`);
// Output: Ja: 100% | Nein: 0% | Total: 1000000000000000000000000

// 6️⃣ Nach 7 Tagen: Proposal finalisieren
// (In Test kann man Zeit mit folgendem schneller laufen lassen)
// Aber auf Blockchain ist es echte 7 Tage!
dao.finalizeProposal(0);

// 7️⃣ Finale Ergebnis prüfen
const proposal = dao.getProposal(0);
console.log(`Status: ${proposal[9]}`);  // "Passed" oder "Failed"
```

### Schritt 3: Python DAO Automation

```python
from web3 import Web3
import time

w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# Contracts laden
mct_address = "0x1234567890abcdef..."
dao_address = "0xabcdef1234567890..."

# ABIs (vereinfacht)
dao_abi = [...]

# Contract Instanzen
dao = w3.eth.contract(address=dao_address, abi=dao_abi)

# Configuration
account0 = w3.eth.accounts[0]
account1 = w3.eth.accounts[1]
password = "password"

# SCENARIO: Abstimmung über Budget
print("=" * 60)
print("🗳️  DAO VOTING DEMO")
print("=" * 60)

# 1️⃣ Proposal erstellen
print("\n1️⃣ Creating proposal...")
w3.geth.personal.unlock_account(account0, password, 300)

tx = dao.functions.createProposal(
    "Increase marketing budget to 50 ETH",
    "Proposal: Allocate 50 ETH for marketing campaign in Q2"
).build_transaction({
    'from': account0,
    'gas': 300000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})

tx_hash = w3.eth.send_transaction(tx)
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print(f"   ✓ Proposal created! TX: {tx_hash.hex()}")

# 2️⃣ Abstimmungen
print("\n2️⃣ Voting...")
proposal_id = 0

# Account 0 stimmt JA
tx = dao.functions.vote(proposal_id, True).build_transaction({
    'from': account0,
    'gas': 200000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})
w3.eth.send_transaction(tx)
print(f"   ✓ Account 0 voted YES (1M Token power)")

# Account 1 stimmt NEIN
w3.geth.personal.unlock_account(account1, password, 300)
tx = dao.functions.vote(proposal_id, False).build_transaction({
    'from': account1,
    'gas': 200000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account1),
    'chainId': 1515
})
w3.eth.send_transaction(tx)
print(f"   ✓ Account 1 voted NO (0 Token power)")

# 3️⃣ Voting Result
print("\n3️⃣ Current results...")
yes_pct, no_pct, total = dao.functions.getVotingResult(proposal_id).call()
print(f"   YES: {yes_pct}%  |  NO: {no_pct}%  |  Total votes: {total}")

# 4️⃣ Proposal Details
print("\n4️⃣ Proposal details...")
prop_data = dao.functions.getProposal(proposal_id).call()
print(f"   Title: {prop_data[1]}")
print(f"   Creator: {prop_data[3]}")
print(f"   Yes Votes: {prop_data[6]}")
print(f"   No Votes: {prop_data[7]}")
print(f"   Status: {prop_data[9]}")
```

---

## 🎯 ERC-20 & DAO Integration

### Das große Bild

```
┌──────────────────────────────────────┐
│         MyToken (ERC-20)             │
│  Gesamtmenge: 1 Million MCT          │
└──────────────┬───────────────────────┘
               │
    ┌──────────┴──────────┐
    │                     │
    ▼                     ▼
Halten von Token    Abstimmen im DAO
(Vermögen)          (Stimmkraft)
    │                     │
    └──────────┬──────────┘
               ▼
    ┌──────────────────────┐
    │   SimpleDAO (DAO)    │
    │ 1 Token = 1 Stimme   │
    └──────────────────────┘
```

**Ablauf:**
1. User erhält MCT Tokens von Owner/Börse
2. Mit Tokens kann User im DAO abstimmen
3. Mehr Tokens = Mehr Abstimmungskraft
4. DAO trifft Entscheidungen basierend auf Abstimmungen

---

## 🚀 Praktische Übungen

### Übung 1: Token Börse simulieren
```bash
# 1. Deploye MyToken
# 2. Owner verteilt Tokens an verschiedene User
#    token.transfer(account1, 100 Token)
#    token.transfer(account2, 50 Token)
#    token.transfer(account3, 25 Token)
# 3. User können Token untereinander handeln
#    account1.transfer(account2, 50 Token)
```

### Übung 2: DAO Abstimmung durchführen
```bash
# 1. Deploye MyToken + SimpleDAO
# 2. Erstelle Proposal über Token Distribution
# 3. Alle Token-Holder stimmen ab
# 4. Finalisiere nach Abstimmungsperiode
# 5. Beobachte wie Ja/Nein Stimmen zusammengezählt werden
```

### Übung 3: Voting Power Analysis
```bash
# Alice hat 1M Token → 100% Stimmen in DAO
# Bob hat 0 Token → 0% Stimmen
# Charlie hat 50k Token → 5% Stimmen

# Wenn Alice und Charlie JA stimmen:
# JA: 1M + 50k = 1.05M (95.45%)
# NEIN: 0 (0%)
# → Proposal passed!

# Aber wenn die Tokens besser verteilt wären:
# Alice 200k, Bob 200k, Charlie 200k... → Mehr Dezentralisierung
```

---

## 🔧 Troubleshooting

### Problem: "Need 100+ tokens to propose"
**Lösung:** Nur der Token-Owner kann Proposals erstellen. Andere User müssen mindestens 100 Token erhalten.

```bash
# Als Owner: Tokens an User geben
token.transfer(user_address, 150 * 10^18)
```

### Problem: "Already voted"
**Lösung:** Jeder User kann nur einmal pro Proposal abstimmen. Die Abstimmung ist unwiderruflich.

### Problem: "Voting still ongoing"
**Lösung:** Du kannst Proposal nicht finalisieren bis 7 Tage vorbei sind.

```bash
# Prüfe wie lange noch übrig ist
remaining = proposal.endTime - block.timestamp
console.log(`Noch ${remaining} Sekunden bis Voting vorbei`)
```

---

## 📊 Zusammenfassung

| Feature | Level 3 (Token) | Level 4 (DAO) |
|---------|-----------------|---------------|
| **Zweck** | Kryptowährung | Governance |
| **Standard** | ERC-20 | Custom (Voting) |
| **Hauptfunktion** | Transfer, Approve | Proposals, Voting |
| **Dezentralisierung** | Hoch (viele halten Token) | Sehr Hoch (DAO wählt) |
| **Real-World Use** | Tokens, Staking | Treasury, Governance |

---

## 🎓 Nächste Schritte

Nach Level 4 kannst du:

1. **Staking Mechanik** hinzufügen (Token locked = mehr Rewards)
2. **Liquidity Pools** bauen (User können Token paaren)
3. **NFT Tokens** erstellen (ERC-721)
4. **Crosschain Bridge** bauen (Tokens auf andere Blockchain übertragen)
5. **Yield Farming** implementieren (Rewards für Liquidity Provider)

**Level 5 kommt bald! 🚀**
