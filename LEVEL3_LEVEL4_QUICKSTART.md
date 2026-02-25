# ⚡ Level 3 & 4 Quick Start

## 🎯 Ziel
In 5 Minuten einen funktionierenden Token mit Voting-System deployen.

---

## 📋 Checklist (Voraussetzungen)

- [ ] Blockchain läuft: `./start-all.sh`
- [ ] Python venv aktiv: `source .venv/bin/activate`
- [ ] Dokumentation gelesen: [TOKENS_AND_DAO.md](TOKENS_AND_DAO.md)

---

## 🚀 Level 3: Token deployen (3 Min)

### Schritt 1: Deployment Tool starten

```bash
cd /home/korbi/Dokumente/private-blockchain
source .venv/bin/activate
python3 deploy_contract_extended.py
```

### Schritt 2: MyToken wählen

```
⛓️  SMART CONTRACT DEPLOYMENT TOOL
1. Counter
2. HelloWorld
3. SimpleBank
4. MyToken ← Drücke 4
5. SimpleDAO
```

### Schritt 3: Deployer Account wählen

```
👤 Available accounts:
   [0] 0x4b65b0ebf7329917b490712fb73c4ad6e50418c6 → 100.0000 ETH
   [1] 0x8a91eff12e3c0a6e0c2c9d0e2a8c2e3f4a5b6c7d → 50.0000 ETH

Select deployer (0-1): 0 ← Drücke 0
```

### Schritt 4: Password eingeben

```
Password for 0x4b65b0e...: your_password_here
```

### Schritt 5: Warten & Merken!

```
✅ DEPLOYMENT SUCCESSFUL!
═══════════════════════════════════════════════════════
Contract:  MyToken
Address:   0x1234567890abcdef1234567890abcdef12345678 ← MERKEN!
TX Hash:   0x5a7c...
Block:     1
Gas Used:  2500000
═══════════════════════════════════════════════════════

💾 Saved to deployed_contracts.json
```

✅ **Token ist live!**

---

## 🗳️ Level 4: DAO deployen (2 Min)

### Schritt 1: Tool wieder starten

```bash
python3 deploy_contract_extended.py
```

### Schritt 2: SimpleDAO wählen

```
5. SimpleDAO ← Drücke 5
```

### Schritt 3: Token Address eintragen

```
⚠️  SimpleDAO requires MyToken address
Token address (or press Enter for demo): 0x1234567890abcdef1234567890abcdef12345678
                                         ↑ Deine MyToken Address!
```

### Schritt 4: Account & Password wie vorher

```bash
Select deployer (0-1): 0
Password for 0x4b65b0e...: your_password_here
```

### Schritt 5: Merken & Feiern! 🎉

```
✅ DEPLOYMENT SUCCESSFUL!
═══════════════════════════════════════════════════════
Contract:  SimpleDAO
Address:   0xabcdef1234567890abcdef1234567890abcdef12 ← MERKEN!
TX Hash:   0x7e2d...
Block:     2
Gas Used:  3200000
═══════════════════════════════════════════════════════
```

✅ **DAO ist live!**

---

## 🎮 Token testen (geth console)

### Verbindung

```bash
geth attach http://127.0.0.1:8545
```

### In der Console

```javascript
// Token Konstanten
const mct_address = "0x1234567890abcdef1234567890abcdef12345678";
const mct_abi = [
  {"constant": true, "inputs": [], "name": "name", "outputs": [{"type": "string"}]},
  {"constant": true, "inputs": [], "name": "symbol", "outputs": [{"type": "string"}]},
  {"constant": true, "inputs": [], "name": "totalSupply", "outputs": [{"type": "uint256"}]},
  {"constant": true, "inputs": [{"name": "account", "type": "address"}], "name": "balanceOf", "outputs": [{"type": "uint256"}]},
  {"constant": false, "inputs": [{"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "transfer", "outputs": [{"type": "bool"}]},
];

// Contract laden
const token = eth.contract(mct_abi).at(mct_address);

// 1️⃣ Token Info
console.log("Token Name:", token.name());
console.log("Token Symbol:", token.symbol());
console.log("Total Supply:", web3.fromWei(token.totalSupply(), "ether"), "MCT");

// 2️⃣ Mein Balance
const my_balance = token.balanceOf(eth.accounts[0]);
console.log("My Balance:", web3.fromWei(my_balance, "ether"), "MCT");

// 3️⃣ Token versenden
personal.unlockAccount(eth.accounts[0], "password", 300);
token.transfer(eth.accounts[1], web3.toWei(100, "ether"));
console.log("✓ Sent 100 MCT to Account 1!");

// 4️⃣ Account 1 Balance prüfen
const acc1_balance = token.balanceOf(eth.accounts[1]);
console.log("Account 1 Balance:", web3.fromWei(acc1_balance, "ether"), "MCT");
```

**Expected Output:**
```
Token Name: My Crypto Token
Token Symbol: MCT
Total Supply: 1000000 MCT
My Balance: 1000000 MCT
✓ Sent 100 MCT to Account 1!
Account 1 Balance: 100 MCT
```

---

## 🗳️ DAO testen (geth console)

```javascript
// DAO Konstanten
const dao_address = "0xabcdef1234567890abcdef1234567890abcdef12";
const dao_abi = [
  {"constant": false, "inputs": [{"name": "_title", "type": "string"}, {"name": "_description", "type": "string"}], "name": "createProposal", "outputs": [{"type": "uint256"}]},
  {"constant": false, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_support", "type": "bool"}], "name": "vote", "outputs": []},
  {"constant": true, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getVotingResult", "outputs": [{"type": "uint256"}, {"type": "uint256"}, {"type": "uint256"}]},
];

// DAO laden
const dao = eth.contract(dao_abi).at(dao_address);

// 1️⃣ Proposal erstellen
personal.unlockAccount(eth.accounts[0], "password", 300);
const proposal_id = dao.createProposal(
  "Sollen wir 10 ETH für Marketing ausgeben?",
  "Proposal: Budget Allocation für Q2 Marketing"
);
console.log("✓ Proposal #" + proposal_id + " created!");

// 2️⃣ Abstimmen (JA)
dao.vote(proposal_id, true);
console.log("✓ Voted YES with 1M Token power!");

// 3️⃣ Account 2 stimmt NEIN
personal.unlockAccount(eth.accounts[1], "password", 300);
dao.vote(proposal_id, false);
console.log("✓ Account 1 voted NO!");

// 4️⃣ Abstimmungsergebnis
const [yes_pct, no_pct, total] = dao.getVotingResult(proposal_id);
console.log("=== VOTING RESULTS ===");
console.log("YES: " + yes_pct + "%");
console.log("NO: " + no_pct + "%");
console.log("Total Votes: " + total);
```

**Expected Output:**
```
✓ Proposal #0 created!
✓ Voted YES with 1M Token power!
✓ Account 1 voted NO!
=== VOTING RESULTS ===
YES: 100%
NO: 0%
Total Votes: 1000000000000000000000000
```

---

## 🐍 Token & DAO mit Python (Vollständiges Beispiel)

### Script: `test_token_dao.py`

```python
#!/usr/bin/env python3
from web3 import Web3
import json

# Connect to blockchain
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
print(f"Connected: {w3.is_connected()}")

# Addresses (from deployment)
MCT_ADDRESS = "0x1234567890abcdef1234567890abcdef12345678"  # Update this!
DAO_ADDRESS = "0xabcdef1234567890abcdef1234567890abcdef12"  # Update this!

# Account info
account0 = w3.eth.accounts[0]
account1 = w3.eth.accounts[1]
password = "password"

# ═══════════════════════════════════════════════════════════════════════════
# LEVEL 3: TOKEN OPERATIONS
# ═══════════════════════════════════════════════════════════════════════════

print("\n" + "="*70)
print("🪙 LEVEL 3: TOKEN OPERATIONS")
print("="*70)

# Token ABI
token_abi = [
    {"constant": True, "inputs": [], "name": "totalSupply", "outputs": [{"type": "uint256"}]},
    {"constant": True, "inputs": [{"name": "account", "type": "address"}], "name": "balanceOf", "outputs": [{"type": "uint256"}]},
    {"constant": False, "inputs": [{"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "transfer", "outputs": [{"type": "bool"}]},
]

# Load token contract
token = w3.eth.contract(address=MCT_ADDRESS, abi=token_abi)

# 1️⃣ Get total supply
total_supply = token.functions.totalSupply().call()
print(f"\n1️⃣ Total Supply: {w3.from_wei(total_supply, 'ether')} MCT")

# 2️⃣ Get balances
balance0 = token.functions.balanceOf(account0).call()
balance1 = token.functions.balanceOf(account1).call()
print(f"2️⃣ Account 0 Balance: {w3.from_wei(balance0, 'ether')} MCT")
print(f"   Account 1 Balance: {w3.from_wei(balance1, 'ether')} MCT")

# 3️⃣ Transfer tokens
print(f"\n3️⃣ Transferring 50 MCT from Account 0 → Account 1...")
w3.geth.personal.unlock_account(account0, password, 300)

tx = token.functions.transfer(
    account1,
    w3.to_wei(50, 'ether')
).build_transaction({
    'from': account0,
    'gas': 100000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})

tx_hash = w3.eth.send_transaction(tx)
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print(f"   ✓ TX: {tx_hash.hex()}")

# 4️⃣ Check new balances
balance0_new = token.functions.balanceOf(account0).call()
balance1_new = token.functions.balanceOf(account1).call()
print(f"\n4️⃣ New Balances:")
print(f"   Account 0: {w3.from_wei(balance0_new, 'ether')} MCT")
print(f"   Account 1: {w3.from_wei(balance1_new, 'ether')} MCT")

# ═══════════════════════════════════════════════════════════════════════════
# LEVEL 4: DAO OPERATIONS
# ═══════════════════════════════════════════════════════════════════════════

print("\n" + "="*70)
print("🗳️  LEVEL 4: DAO OPERATIONS")
print("="*70)

# DAO ABI
dao_abi = [
    {"constant": False, "inputs": [{"name": "_title", "type": "string"}, {"name": "_description", "type": "string"}], "name": "createProposal", "outputs": [{"type": "uint256"}]},
    {"constant": False, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_support", "type": "bool"}], "name": "vote", "outputs": []},
    {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getVotingResult", "outputs": [{"type": "uint256"}, {"type": "uint256"}, {"type": "uint256"}]},
]

# Load DAO contract
dao = w3.eth.contract(address=DAO_ADDRESS, abi=dao_abi)

# 1️⃣ Create proposal
print(f"\n1️⃣ Creating proposal...")
tx = dao.functions.createProposal(
    "Should we invest in AI research?",
    "Proposal: Allocate 100K USD for AI research initiatives"
).build_transaction({
    'from': account0,
    'gas': 300000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})

tx_hash = w3.eth.send_transaction(tx)
receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
proposal_id = 0  # First proposal
print(f"   ✓ Proposal #{proposal_id} created")

# 2️⃣ Vote YES (Account 0 with 1M Token power)
print(f"\n2️⃣ Account 0 voting YES (1M MCT power)...")
tx = dao.functions.vote(proposal_id, True).build_transaction({
    'from': account0,
    'gas': 200000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account0),
    'chainId': 1515
})
w3.eth.send_transaction(tx)
print(f"   ✓ Vote registered!")

# 3️⃣ Vote NO (Account 1 with 50 Token power)
print(f"\n3️⃣ Account 1 voting NO (50 MCT power)...")
w3.geth.personal.unlock_account(account1, password, 300)
tx = dao.functions.vote(proposal_id, False).build_transaction({
    'from': account1,
    'gas': 200000,
    'gasPrice': w3.eth.gas_price,
    'nonce': w3.eth.get_transaction_count(account1),
    'chainId': 1515
})
w3.eth.send_transaction(tx)
print(f"   ✓ Vote registered!")

# 4️⃣ Get voting results
print(f"\n4️⃣ Current voting results...")
yes_pct, no_pct, total_votes = dao.functions.getVotingResult(proposal_id).call()
print(f"   YES: {yes_pct}%")
print(f"   NO: {no_pct}%")
print(f"   Total Votes: {total_votes}")

print("\n" + "="*70)
print("✅ Test completed!")
print("="*70)
```

### Ausführen

```bash
# Update MCT_ADDRESS und DAO_ADDRESS im Script!
python3 test_token_dao.py
```

---

## 📝 Wichtige Adressen speichern

Erstelle eine Datei `.addresses.json`:

```bash
cat > .addresses.json << EOF
{
  "MyToken": "0x1234567890abcdef1234567890abcdef12345678",
  "SimpleDAO": "0xabcdef1234567890abcdef1234567890abcdef12",
  "accounts": {
    "account0": "0x4b65b0ebf7329917b490712fb73c4ad6e50418c6",
    "account1": "0x8a91eff12e3c0a6e0c2c9d0e2a8c2e3f4a5b6c7d"
  }
}
EOF
```

Später kannst du die Adressen auslesen:

```bash
# Bash
token_addr=$(cat .addresses.json | grep MyToken | cut -d'"' -f4)
echo $token_addr

# Python
import json
with open('.addresses.json') as f:
    addrs = json.load(f)
    token = addrs['MyToken']
    print(token)
```

---

## 🐛 Häufige Fehler

### ❌ "Not connected to blockchain"
```bash
# Lösung: Starten Sie die Blockchain
./start-all.sh
# Dann warten Sie 15 Sekunden
```

### ❌ "Invalid address format"
```bash
# Fehler: Falsche Adresse eingeben
Token address (or press Enter for demo): 0x123  ← Zu kurz!

# Lösung: Vollständige Adresse eingeben
Token address (or press Enter for demo): 0x1234567890abcdef1234567890abcdef12345678
```

### ❌ "Already voted"
```bash
# Fehler: Zwei Mal abstimmen
dao.vote(0, true)
dao.vote(0, true)  ← Fehler!

# Lösung: Nur einmal pro Proposal abstimmen
```

### ❌ "Need 100+ tokens to propose"
```bash
# Fehler: User ohne Tokens erstellt Proposal
dao.createProposal("...", "...")  ← Error!

# Lösung: Token an User geben
token.transfer(user, 100 * 10^18)
```

---

## 🎓 Was kommt als nächstes?

Nach Level 4 kannst du:

1. **Level 5: Staking** - Token holders erhalten Belohnungen
2. **Level 6: Liquidity Pools** - Dezentralisierte Börse (DEX)
3. **Level 7: NFT Contracts** - Nicht-fungible Tokens
4. **Level 8: Multi-Sig Wallet** - Mehrfach-Unterschrift Sicherheit

---

## 📚 Weitere Ressourcen

- [TOKENS_AND_DAO.md](TOKENS_AND_DAO.md) - Detaillierte Erklärungen
- [deployed_contracts.json](deployed_contracts.json) - Deployment History
- Geth Docs: https://geth.ethereum.org/docs
- Solidity Docs: https://docs.soliditylang.org/

---

**🚀 Viel Erfolg beim Deployen!**
