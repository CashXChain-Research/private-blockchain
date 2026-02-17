# Sending Transactions in Private PoA Network

Complete guide for sending test transactions between accounts in your private Ethereum PoA network.

## Prerequisites

- ✅ At least one validator node is running
- ✅ At least 2 accounts created
- ✅ **Personal API enabled**: Node must be started with `--http.api "personal"` (or include `personal` in the API list)
- ✅ **Accounts prefunded**: In Clique PoA, accounts need initial balance via `genesis.json` `alloc` field (block rewards may be zero)

## Connect to Node

### HTTP (Recommended)

```bash
# Validator 1
geth attach http://127.0.0.1:8545

# Validator 2
geth attach http://127.0.0.1:8547
```

### IPC (Alternative)

```bash
# Validator 1
geth attach ./validator1/data/geth.ipc

# Validator 2
geth attach ./validator2/data/geth.ipc
```

**Expected output:**
```
Welcome to the Geth JavaScript console!
> 
```

## Complete Transaction Flow

```javascript
// 1. List accounts
eth.accounts

// 2. Set variables for clarity
sender = eth.accounts[0]
receiver = eth.accounts[1]

// 3. Check balances
web3.fromWei(eth.getBalance(sender), "ether")
web3.fromWei(eth.getBalance(receiver), "ether")

// 4. Unlock sender account
personal.unlockAccount(sender, "validator1", 0)

// 5. Send transaction
txHash = eth.sendTransaction({
  from: sender,
  to: receiver,
  value: web3.toWei(1, "ether")
})

// 6. Wait 5-10 seconds (block time is 5 seconds), then check receipt
eth.getTransactionReceipt(txHash)

// 7. Verify balances
web3.fromWei(eth.getBalance(sender), "ether")
web3.fromWei(eth.getBalance(receiver), "ether")
```

## Step-by-Step Explanation

### 1. List Accounts

```javascript
eth.accounts
```

Returns array of account addresses available on this node.

### 2. Check Balances

```javascript
// In Wei (raw)
eth.getBalance(sender)

// In Ether (readable)
web3.fromWei(eth.getBalance(sender), "ether")
```

**Critical:** If balance is 0, account must be prefunded via `genesis.json` `alloc` field. In Clique PoA, block rewards may be zero, so accounts won't receive funds from mining.

### 3. Unlock Account

```javascript
personal.unlockAccount(sender, "password", 0)
```

**Parameters:**
- `sender` - Account address to unlock
- `"password"` - Account password
- `0` - Duration in seconds (0 = unlock indefinitely)

**Prerequisite:** Node must expose `personal` API:
```bash
--http.api "eth,net,web3,personal,miner,admin"
```

### 4. Send Transaction

```javascript
txHash = eth.sendTransaction({
  from: sender,
  to: receiver,
  value: web3.toWei(1, "ether")
})
```

Returns transaction hash (save this for tracking).

### 5. Check Transaction Receipt

```javascript
eth.getTransactionReceipt(txHash)
```

**Wait 5-10 seconds** before checking (block time is 5 seconds).

**Success indicators:**
- `status: "0x1"` - Transaction successful
- `blockNumber` - Block number where included
- `gasUsed: 21000` - Gas consumed (standard for simple transfers)

**If `null`:** Transaction is still pending or failed (see Troubleshooting).

### 6. Verify Balances

```javascript
web3.fromWei(eth.getBalance(sender), "ether")    // Should be reduced
web3.fromWei(eth.getBalance(receiver), "ether")  // Should be increased
```

## Complete Example

```javascript
> sender = eth.accounts[0]
"0x1234567890123456789012345678901234567890"

> receiver = eth.accounts[1]
"0xabcdefabcdefabcdefabcdefabcdefabcdefabcd"

> web3.fromWei(eth.getBalance(sender), "ether")
1000000

> personal.unlockAccount(sender, "validator1", 0)
true

> txHash = eth.sendTransaction({
    from: sender,
    to: receiver,
    value: web3.toWei(10, "ether")
  })
"0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef12"

> // Wait 5-10 seconds...

> eth.getTransactionReceipt(txHash)
{
  blockHash: "0x...",
  blockNumber: 1,
  status: "0x1",
  gasUsed: 21000,
  ...
}

> web3.fromWei(eth.getBalance(receiver), "ether")
10
```

## Troubleshooting

### Account is Locked

**Error:**
```
Error: account is locked
```

**Solution:**
```javascript
personal.unlockAccount(sender, "password", 0)
```

**If this fails:** Node must be started with `--allow-insecure-unlock` flag for HTTP unlock.

### Personal API Not Enabled

**Error:**
```
Error: method personal_unlockAccount does not exist
```

**Solution:** Restart node with `personal` in API list:
```bash
--http.api "eth,net,web3,personal,miner,admin"
```

### Insufficient Funds

**Error:**
```
Error: insufficient funds for gas * price + value
```

**Solution:**
1. Check balance: `web3.fromWei(eth.getBalance(sender), "ether")`
2. **Prefund account via `genesis.json` `alloc` field:**
   ```json
   "alloc": {
     "0xYourAccountAddress": {
       "balance": "1000000000000000000000000"
     }
   }
   ```
3. Re-initialize blockchain: `geth init --datadir ./data genesis.json`

**Note:** In Clique PoA, block rewards may be zero, so accounts must be prefunded in genesis.

### Transaction Receipt is Null/Pending

**Symptom:**
```javascript
eth.getTransactionReceipt(txHash)  // Returns null
```

**Solutions:**

1. **Wait longer** (block time is 5 seconds):
   ```javascript
   // Wait 10-15 seconds, then check again
   eth.getTransactionReceipt(txHash)
   ```

2. **Check if mining is enabled:**
   ```javascript
   miner.hashrate  // Should be > 0
   ```

3. **Check block production:**
   ```javascript
   eth.blockNumber  // Should be increasing
   ```

4. **Check pending transactions:**
   ```javascript
   txpool.status
   txpool.content
   ```

5. **Check validators are connected:**
   ```javascript
   admin.peers  // Should show connected peers
   ```

### Transaction Not Confirming

**Checklist:**
- [ ] Validator node is running
- [ ] Mining enabled: `miner.hashrate > 0`
- [ ] Blocks being produced: `eth.blockNumber` increases
- [ ] Validators connected: `admin.peers.length > 0`
- [ ] Account unlocked: `personal.unlockAccount(...)`
- [ ] Sufficient balance: `eth.getBalance(sender) > value + gas`

## Quick Reference

### Account Management
```javascript
eth.accounts                                    // List accounts
eth.getBalance(address)                         // Balance in Wei
web3.fromWei(balance, "ether")                 // Convert to Ether
personal.unlockAccount(address, "pass", 0)      // Unlock account
```

### Transaction Management
```javascript
eth.sendTransaction({from, to, value})          // Send transaction
eth.getTransaction(txHash)                     // Get transaction
eth.getTransactionReceipt(txHash)              // Get receipt
eth.getTransactionCount(address)               // Get nonce
txpool.status                                  // Pending status
```

### Network Status
```javascript
eth.blockNumber                                // Current block
eth.getBlock("latest")                         // Latest block
miner.hashrate                                 // Mining status
admin.peers                                    // Connected peers
```

## Important Notes

### Clique PoA Specifics

1. **Block Rewards:** May be zero in PoA networks. Accounts must be prefunded via `genesis.json` `alloc` field.

2. **Account Funding:** Add accounts to genesis `alloc` before initialization:
   ```json
   "alloc": {
     "0xAccountAddress": {
       "balance": "1000000000000000000000000"  // 1,000,000 ETH in Wei
     }
   }
   ```

3. **Block Time:** 5 seconds (configured in `genesis.json` `clique.period`).

4. **Transaction Finality:** Immediate upon block inclusion (no chain reorgs in PoA).

### Security Notes

- `--allow-insecure-unlock` is for **local testing only**
- Never use in production environments
- Keep passwords and private keys secure
- Accounts unlocked via console remain unlocked until node restarts
