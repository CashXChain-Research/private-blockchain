# Full Start Command for Validator 2

This document provides the complete Geth start command for Validator 2 with detailed explanations for each flag.

## Complete Command

### Linux/Mac (Single Line):

```bash
geth --datadir ./data --networkid 1515 --http --http.addr "127.0.0.1" --http.port 8547 --http.api "eth,net,web3,personal,miner,admin" --http.corsdomain "*" --port 30304 --nodiscover --allow-insecure-unlock --unlock "0xYOUR_VALIDATOR_ADDRESS" --password ./password.txt --mine --miner.etherbase "0xYOUR_VALIDATOR_ADDRESS" --verbosity 3
```

### Linux/Mac (Multi-line for readability):

```bash
geth \
  --datadir ./data \
  --networkid 1515 \
  --http \
  --http.addr "127.0.0.1" \
  --http.port 8547 \
  --http.api "eth,net,web3,personal,miner,admin" \
  --http.corsdomain "*" \
  --port 30304 \
  --nodiscover \
  --allow-insecure-unlock \
  --unlock "0xYOUR_VALIDATOR_ADDRESS" \
  --password ./password.txt \
  --mine \
  --miner.etherbase "0xYOUR_VALIDATOR_ADDRESS" \
  --verbosity 3
```

### Windows (Single Line):

```bash
geth --datadir .\data --networkid 1515 --http --http.addr "127.0.0.1" --http.port 8547 --http.api "eth,net,web3,personal,miner,admin" --http.corsdomain "*" --port 30304 --nodiscover --allow-insecure-unlock --unlock "0xYOUR_VALIDATOR_ADDRESS" --password .\password.txt --mine --miner.etherbase "0xYOUR_VALIDATOR_ADDRESS" --verbosity 3
```

### Windows (Multi-line for readability):

```bash
geth ^
  --datadir .\data ^
  --networkid 1515 ^
  --http ^
  --http.addr "127.0.0.1" ^
  --http.port 8547 ^
  --http.api "eth,net,web3,personal,miner,admin" ^
  --http.corsdomain "*" ^
  --port 30304 ^
  --nodiscover ^
  --allow-insecure-unlock ^
  --unlock "0xYOUR_VALIDATOR_ADDRESS" ^
  --password .\password.txt ^
  --mine ^
  --miner.etherbase "0xYOUR_VALIDATOR_ADDRESS" ^
  --verbosity 3
```

**Note:** Replace `0xYOUR_VALIDATOR_ADDRESS` with your actual validator 2 address. You can get it with:
```bash
geth account list --datadir ./data
```

---

## Port Configuration for Validator 2

**Important:** Validator 2 uses different ports than Validator 1 to avoid conflicts when running both nodes on the same machine:

| Service | Validator 1 | Validator 2 |
|---------|-------------|-------------|
| HTTP RPC | 8545 | **8547** |
| WebSocket | 8546 | 8548 |
| P2P Network | 30303 | **30304** |

---

## Flag-by-Flag Explanations

### `--datadir ./data`

**Purpose:** Specifies the data directory where Geth stores blockchain data, keystore files, and node configuration.

**What it does:**
- Points to the location of the blockchain database for validator 2
- Contains the `geth/` subdirectory with chain data
- Contains the `keystore/` subdirectory with validator 2's account files
- All validator 2-specific data is stored here

**Why it's needed:** Geth needs to know where to find and store blockchain data. Each validator has its own data directory to maintain separate blockchain states and accounts.

**Example value:** `./data` (relative path from validator2/ directory) or `C:\path\to\validator2\data` (absolute path)

**Note:** This should point to `validator2/data`, not `validator1/data`.

---

### `--networkid 1515`

**Purpose:** Sets the network identifier for this blockchain network.

**What it does:**
- Identifies which network this node belongs to
- Must match the `chainId` in `genesis.json` (1515)
- Prevents nodes from different networks from connecting
- Used for transaction replay protection

**Why it's needed:** Ensures this validator only connects to other nodes on the same private network (chain ID 1515), preventing accidental connections to mainnet or other networks.

**Note:** Both validators must use the same networkid (1515) to communicate with each other.

---

### `--http`

**Purpose:** Enables the HTTP JSON-RPC API server.

**What it does:**
- Starts an HTTP server that accepts JSON-RPC requests
- Allows external applications to interact with the node
- Provides programmatic access to blockchain data and operations
- Required for tools like MetaMask, web3.js, ethers.js, etc.

**Why it's needed:** Enables communication with the node via HTTP. Without this, you can only interact with the node through the console or IPC.

**Default behavior:** When enabled, defaults to `127.0.0.1:8545` if no address/port specified. We override this with custom port 8547.

---

### `--http.addr "127.0.0.1"`

**Purpose:** Sets the IP address where the HTTP JSON-RPC server listens.

**What it does:**
- Binds the HTTP server to a specific network interface
- `127.0.0.1` (localhost) means only local connections are accepted
- Prevents external access from other machines

**Why it's needed:** 
- **Security:** For local testing, binding to `127.0.0.1` prevents external access
- **Isolation:** Ensures only local applications can connect
- **Safety:** Reduces attack surface for development environments

**Alternative values:**
- `0.0.0.0` - Listen on all network interfaces (allows external access - use with caution)
- `192.168.1.100` - Listen on specific IP address

**Security note:** For production, consider using `127.0.0.1` and setting up a reverse proxy if external access is needed.

---

### `--http.port 8547`

**Purpose:** Sets the TCP port number for the HTTP JSON-RPC server.

**What it does:**
- Defines which port the HTTP API listens on
- **Validator 2 uses port 8547** (different from Validator 1's 8545)
- Must be unique when running multiple nodes on the same machine

**Why it's needed:** 
- **Custom port:** Allows you to specify a different port if 8545 is already in use
- **Multiple nodes:** When running multiple validators, each needs a unique HTTP port
- **Port conflicts:** Avoids conflicts with Validator 1 and other services

**Port allocation:**
- Validator 1: `8545` (standard)
- **Validator 2: `8547`** (to avoid conflicts)
- Mainnet default: `8545`

**Usage:** Connect to this port via HTTP: `http://127.0.0.1:8547`

**Note:** You can use any available port, but 8547 is a common choice for the second node.

---

### `--http.api "eth,net,web3,personal,miner,admin"`

**Purpose:** Specifies which API namespaces are available over the HTTP interface.

**What it does:**
- Controls which JSON-RPC methods can be called
- Each namespace provides different functionality
- Security feature to limit exposed APIs

**Available namespaces:**
- `eth` - Ethereum blockchain operations (get balance, send transaction, etc.)
- `net` - Network information (peer count, network ID, etc.)
- `web3` - Web3 utility functions (client version, SHA3, etc.)
- `personal` - Account management (unlock account, list accounts, etc.)
- `miner` - Mining/block production control (start/stop mining, set gas price, etc.)
- `admin` - Administrative functions (add/remove peers, node info, etc.)
- `txpool` - Transaction pool operations (pending transactions, etc.)
- `debug` - Debugging functions (trace transactions, etc.)
- `clique` - Clique consensus operations (get signers, propose validator, etc.)

**Why it's needed:**
- **Security:** Limits what operations can be performed remotely
- **Functionality:** Enables the APIs needed for validator operations
- **Best practice:** Only enable APIs you actually need

**For validators, we include:**
- `eth` - Core blockchain operations
- `net` - Network status
- `web3` - Utility functions
- `personal` - Account management (needed for unlocking)
- `miner` - Block production control
- `admin` - Peer management and node administration

---

### `--http.corsdomain "*"`

**Purpose:** Sets the allowed CORS (Cross-Origin Resource Sharing) domains for HTTP requests.

**What it does:**
- Allows web applications from other domains to make requests to this node
- `"*"` allows requests from any origin (wildcard)
- Prevents CORS errors when accessing from web browsers

**Why it's needed:**
- **Web apps:** Enables browser-based dApps to connect to your node
- **Development:** Allows testing with web interfaces
- **Flexibility:** `"*"` is convenient for local development

**Security note:** 
- `"*"` allows any website to make requests (use only for local testing)
- For production, specify exact domains: `--http.corsdomain "https://yourdomain.com"`
- For local development only, `"*"` is acceptable

**Alternative:** `--http.corsdomain "http://localhost:3000,http://127.0.0.1:3000"` (specific domains)

---

### `--port 30304`

**Purpose:** Sets the TCP port for peer-to-peer (P2P) network communication.

**What it does:**
- Defines the port for node-to-node communication
- Used for discovering and connecting to other nodes
- **Validator 2 uses port 30304** (different from Validator 1's 30303)

**Why it's needed:**
- **P2P network:** Validators need to communicate with each other
- **Custom port:** Allows specifying a different port if needed
- **Multiple nodes:** Each validator must use a different P2P port when running on the same machine

**Port allocation:**
- Validator 1: `30303` (standard)
- **Validator 2: `30304`** (to avoid conflicts)

**Note:** This is different from the HTTP port. The P2P port is for node-to-node communication, while HTTP port is for API access.

**Connection:** When connecting validators, use this port:
```javascript
admin.addPeer("enode://...@127.0.0.1:30304")
```

---

### `--nodiscover`

**Purpose:** Disables the peer discovery mechanism.

**What it does:**
- Prevents the node from automatically discovering other nodes on the network
- Node will only connect to manually added peers
- Useful for private networks

**Why it's needed:**
- **Private network:** Prevents connection to public Ethereum networks
- **Isolation:** Keeps the network private and controlled
- **Security:** Prevents accidental connections to unwanted nodes

**How to connect nodes:** Use `admin.addPeer()` to manually connect validators:
```javascript
// From Validator 1 console
admin.addPeer("enode://...@127.0.0.1:30304")  // Connect to Validator 2

// From Validator 2 console
admin.addPeer("enode://...@127.0.0.1:30303")  // Connect to Validator 1
```

**Alternative:** Remove this flag if you want automatic peer discovery (not recommended for private networks).

---

### `--allow-insecure-unlock`

**Purpose:** Allows account unlocking over HTTP/WS interfaces (security bypass for local testing).

**What it does:**
- Permits `personal.unlockAccount()` to work over HTTP/WebSocket
- Normally disabled for security (unlocking over network is dangerous)
- Bypasses security restriction for local development

**Why it's needed:**
- **Local testing:** Convenient for development environments
- **Automation:** Allows scripts to unlock accounts programmatically
- **Ease of use:** Simplifies local node management

**Security warning:** 
- ⚠️ **NEVER use in production!** This allows account unlocking over the network
- ⚠️ **Only for localhost!** Only safe when HTTP is bound to 127.0.0.1
- ⚠️ **Development only!** Remove this flag for production deployments

**Alternative:** Remove this flag and unlock accounts only via console or IPC.

---

### `--unlock "0xYOUR_VALIDATOR_ADDRESS"`

**Purpose:** Automatically unlocks the specified account when the node starts.

**What it does:**
- Unlocks the validator 2 account at startup
- Account can sign transactions without manual unlock
- Required for mining/block production

**Why it's needed:**
- **Mining:** Validator needs unlocked account to sign blocks
- **Automation:** Allows unattended node operation
- **Convenience:** No need to manually unlock after each restart

**How to get Validator 2 address:**
```bash
geth account list --datadir ./data
```

**Security note:** 
- Account is unlocked as long as node is running
- Combined with `--password`, uses password file for unlocking
- Only safe with `--allow-insecure-unlock` on localhost

**Format:** Must include `0x` prefix: `"0x1234...abcd"`

**Important:** This must be Validator 2's address, not Validator 1's address!

---

### `--password ./password.txt`

**Purpose:** Specifies the file containing the password for the unlocked account.

**What it does:**
- Reads password from file (avoids interactive prompt)
- Used to unlock the account specified in `--unlock`
- Enables automated/unattended operation

**Why it's needed:**
- **Automation:** Allows scripts to start nodes without user interaction
- **Convenience:** No need to type password each time
- **Unattended operation:** Enables background/daemon operation

**File format:** Plain text file containing the account password (one line)

**File location:** Should be in the `validator2/` directory: `./password.txt`

**Security note:**
- ⚠️ Password is stored in plain text
- ⚠️ File should have restricted permissions (chmod 600 on Linux/Mac)
- ⚠️ Never commit password files to version control
- ⚠️ Use only for local development/testing

**Example password.txt content:**
```
validator2
```

**Note:** This should be Validator 2's password file, not Validator 1's.

---

### `--mine`

**Purpose:** Enables block mining/production for Clique PoA consensus.

**What it does:**
- Starts the mining/block production process
- Validator will create blocks according to Clique consensus rules
- Blocks are produced at the interval specified in genesis.json (5 seconds)

**Why it's needed:**
- **Block production:** Validator must mine to create blocks
- **Network operation:** Without mining, no blocks are created
- **Consensus:** Required for PoA validators to participate in consensus

**How it works:**
- Validator checks if it's their turn to create a block
- If authorized (in `extraData`), creates and signs a block
- Block time is controlled by `clique.period` in genesis.json (5 seconds)

**Note:** In Clique PoA, "mining" means block production by authorized validators, not proof-of-work mining.

**Both validators:** Both Validator 1 and Validator 2 should have `--mine` enabled to participate in block production.

---

### `--miner.etherbase "0xYOUR_VALIDATOR_ADDRESS"`

**Purpose:** Sets the address that receives block rewards (mining rewards).

**What it does:**
- Specifies which account receives the block reward
- In PoA networks, this is typically the validator's own address
- Block rewards (if any) go to this address

**Why it's needed:**
- **Rewards:** Directs any block rewards to the validator
- **Consistency:** Should match the unlocked validator address
- **Clarity:** Makes it explicit where rewards go

**Note:** In many PoA networks, block rewards may be disabled or set to zero. This flag ensures any rewards go to the validator.

**Format:** Must match the address in `--unlock` and include `0x` prefix.

**Important:** This should be Validator 2's address, matching the `--unlock` address.

---

### `--verbosity 3`

**Purpose:** Sets the logging verbosity level.

**What it does:**
- Controls how much detail is logged to the console
- Higher numbers = more detailed logs
- Affects what information is displayed

**Verbosity levels:**
- `0` - Silent (only errors)
- `1` - Error level
- `2` - Warn level
- `3` - Info level (recommended for development)
- `4` - Debug level
- `5` - Trace level (very verbose)
- `6` - Debug level (most verbose)

**Why it's needed:**
- **Debugging:** Level 3 provides useful information without being overwhelming
- **Monitoring:** See block production, peer connections, etc.
- **Development:** Helps understand what the node is doing

**For production:** Consider `--verbosity 2` (warnings and errors only) to reduce log volume.

---

## Block Time Configuration

**Note:** The block time (5 seconds) is **not** set via command-line flags. It's configured in the `genesis.json` file:

```json
"clique": {
  "period": 5,  // Block time in seconds
  "epoch": 30000
}
```

The `--mine` flag enables block production, and Geth reads the block time from the genesis configuration.

---

## Clique PoA Consensus

Clique PoA consensus is **automatically enabled** when:
1. The genesis.json contains Clique configuration (`"clique": { "period": 5 }`)
2. The blockchain is initialized with that genesis.json
3. The `--mine` flag is used to start block production

No additional flags are needed to enable Clique - it's determined by the genesis block configuration.

---

## Complete Example with Real Address

Replace `0xYOUR_VALIDATOR_ADDRESS` with your actual validator 2 address:

```bash
# First, get your validator 2 address
VALIDATOR_ADDR=$(geth account list --datadir ./data | head -n 1 | awk '{print $3}' | tr -d '{' | tr -d '}')

# Then start the node
geth \
  --datadir ./data \
  --networkid 1515 \
  --http \
  --http.addr "127.0.0.1" \
  --http.port 8547 \
  --http.api "eth,net,web3,personal,miner,admin" \
  --http.corsdomain "*" \
  --port 30304 \
  --nodiscover \
  --allow-insecure-unlock \
  --unlock "$VALIDATOR_ADDR" \
  --password ./password.txt \
  --mine \
  --miner.etherbase "$VALIDATOR_ADDR" \
  --verbosity 3
```

---

## Port Summary

**Validator 2 Port Configuration:**

| Service | Port | Access URL |
|---------|------|------------|
| HTTP RPC | 8547 | `http://127.0.0.1:8547` |
| WebSocket | 8548 | `ws://127.0.0.1:8548` |
| P2P Network | 30304 | Used for node-to-node communication |

**Comparison with Validator 1:**

| Service | Validator 1 | Validator 2 |
|---------|-------------|-------------|
| HTTP RPC | 8545 | 8547 |
| WebSocket | 8546 | 8548 |
| P2P Network | 30303 | 30304 |

---

## Security Checklist

Before using this command, ensure:

- [ ] HTTP is bound to `127.0.0.1` (localhost only)
- [ ] `--allow-insecure-unlock` is only used for local testing
- [ ] Password file has restricted permissions (`chmod 600` on Linux/Mac)
- [ ] Password file is in `.gitignore` (not committed to version control)
- [ ] Network is isolated (private network, not exposed to internet)
- [ ] Firewall rules prevent external access (if applicable)
- [ ] Using Validator 2's address (not Validator 1's)
- [ ] Using Validator 2's password file (not Validator 1's)

---

## Troubleshooting

### Error: "account unlock with HTTP access is forbidden"

**Solution:** Ensure `--allow-insecure-unlock` is included (for local testing only).

### Error: "Fatal: Failed to unlock account"

**Solution:** 
- Verify password in `password.txt` is correct for Validator 2
- Check that account address in `--unlock` matches Validator 2's account
- Ensure Validator 2 account exists: `geth account list --datadir ./data`

### Error: "Fatal: Account does not exist"

**Solution:** Create the Validator 2 account first:
```bash
geth account new --datadir ./data --password ./password.txt
```

### Error: "Address already in use" (port conflict)

**Solution:** 
- Check if port 8547 is already in use
- Verify Validator 1 is using 8545, not 8547
- Use `netstat` or `lsof` to check port usage:
  ```bash
  # Linux/Mac
  lsof -i :8547
  
  # Windows
  netstat -ano | findstr :8547
  ```

### Blocks not being produced

**Solution:**
- Verify Validator 2 address is in `extraData` in genesis.json
- Check that `--mine` flag is present
- Ensure account is unlocked
- Verify blockchain was initialized with correct genesis.json
- Check that Validator 2 is connected to Validator 1

### Validators not connecting

**Solution:**
1. Get Validator 1's enode address:
   ```bash
   geth attach http://127.0.0.1:8545
   > admin.nodeInfo.enode
   ```

2. Connect from Validator 2:
   ```bash
   geth attach http://127.0.0.1:8547
   > admin.addPeer("enode://...@127.0.0.1:30303")
   ```

---

## Next Steps

After starting Validator 2:

1. **Check it's running:**
   ```bash
   geth attach http://127.0.0.1:8547
   > eth.blockNumber
   > clique.getSigners()
   ```

2. **Connect to Validator 1:**
   ```bash
   geth attach http://127.0.0.1:8547
   > admin.addPeer("enode://...@127.0.0.1:30303")
   ```

3. **Verify both validators are producing blocks:**
   ```bash
   # Check Validator 1
   geth attach http://127.0.0.1:8545
   > eth.blockNumber
   > admin.peers
   
   # Check Validator 2
   geth attach http://127.0.0.1:8547
   > eth.blockNumber
   > admin.peers
   ```

4. **Monitor block production:**
   - Both validators should be creating blocks
   - Block numbers should increase every ~5 seconds
   - Both validators should show in `clique.getSigners()`

---

## Differences from Validator 1

Key differences in Validator 2's configuration:

1. **HTTP Port:** 8547 (vs 8545 for Validator 1)
2. **P2P Port:** 30304 (vs 30303 for Validator 1)
3. **Data Directory:** `./data` in `validator2/` directory (vs `validator1/data`)
4. **Account:** Validator 2's account address (vs Validator 1's address)
5. **Password File:** `validator2/password.txt` (vs `validator1/password.txt`)

All other flags are identical to ensure both validators operate consistently on the same network.
