# Initialize Validator Nodes with Custom Genesis.json

This guide provides exact commands to initialize both validator nodes using the custom `genesis.json` file.

## Prerequisites

Before initializing, ensure:
- ✅ Validator accounts have been created (see `CREATE_VALIDATORS.md`)
- ✅ `genesis.json` has been updated with actual validator addresses in the `extraData` field
- ✅ The `genesis.json` file is in the root directory
- ✅ Validator data directories exist: `validator1/data` and `validator2/data`

---

## Initialization Commands

### Option 1: Run from Root Directory (Recommended)

If you're in the root directory (`private-blockchain/`):

#### Windows (PowerShell or Command Prompt):

```bash
# Initialize Validator 1
geth init --datadir .\validator1\data genesis.json

# Initialize Validator 2
geth init --datadir .\validator2\data genesis.json
```

#### Linux/Mac:

```bash
# Initialize Validator 1
geth init --datadir ./validator1/data genesis.json

# Initialize Validator 2
geth init --datadir ./validator2/data genesis.json
```

---

### Option 2: Run from Validator Directories

If you're inside the `validator1/` or `validator2/` directory:

#### Windows:

**From validator1/ directory:**
```bash
geth init --datadir .\data ..\genesis.json
```

**From validator2/ directory:**
```bash
geth init --datadir .\data ..\genesis.json
```

#### Linux/Mac:

**From validator1/ directory:**
```bash
geth init --datadir ./data ../genesis.json
```

**From validator2/ directory:**
```bash
geth init --datadir ./data ../genesis.json
```

---

## Complete Command Sequence

Here's the complete sequence from the root directory:

### Windows:

```bash
# Navigate to root directory (if not already there)
cd C:\Users\Nils\Documents\_CashXChain\private-blockchain

# Initialize Validator 1
geth init --datadir .\validator1\data genesis.json

# Initialize Validator 2
geth init --datadir .\validator2\data genesis.json
```

### Linux/Mac:

```bash
# Navigate to root directory (if not already there)
cd ~/private-blockchain

# Initialize Validator 1
geth init --datadir ./validator1/data genesis.json

# Initialize Validator 2
geth init --datadir ./validator2/data genesis.json
```

---

## Expected Output

When you run the initialization commands, you should see output like:

```
INFO [XX-XX|XX:XX:XX] Maximum peer count                       ETH=50 LES=0 total=50
INFO [XX-XX|XX:XX:XX] Starting peer-to-peer node               instance=Geth/vX.X.X
INFO [XX-XX|XX:XX:XX] Allocated cache and file handles         database=...\validator1\data\geth\chaindata cache=16.00MiB handles=16
INFO [XX-XX|XX:XX:XX] Writing custom genesis block
INFO [XX-XX|XX:XX:XX] Persisted trie from memory database      nodes=X size=X.X KiB time=X.XXXms gcnodes=X gcsize=X.X KiB gctime=X.XXXms livenodes=X livesize=X.X KiB
INFO [XX-XX|XX:XX:XX] Successfully wrote genesis state        database=chaindata hash=XXXXX..XXXXX
INFO [XX-XX|XX:XX:XX] Allocated cache and file handles         database=...\validator1\data\geth\lightchaindata cache=16.00MiB handles=16
INFO [XX-XX|XX:XX:XX] Writing custom genesis block
INFO [XX-XX|XX:XX:XX] Persisted trie from memory database      nodes=X size=X.X KiB time=X.XXXms gcnodes=X gcsize=X.X KiB gctime=X.XXXms livenodes=X livesize=X.X KiB
INFO [XX-XX|XX:XX:XX] Successfully wrote genesis state         database=lightchaindata hash=XXXXX..XXXXX
```

**Key indicators of success:**
- ✅ "Writing custom genesis block"
- ✅ "Successfully wrote genesis state"
- ✅ No error messages

---

## Command Breakdown

### `geth init`

**Purpose:** Initializes a new blockchain database with the genesis block configuration.

**Parameters:**
- `--datadir <path>` - Specifies the data directory where blockchain data will be stored
  - For validator1: `./validator1/data` or `.\validator1\data`
  - For validator2: `./validator2/data` or `.\validator2\data`
- `<genesis.json>` - Path to the genesis configuration file
  - From root: `genesis.json`
  - From validator directory: `../genesis.json`

**What it does:**
1. Reads the `genesis.json` file
2. Creates the initial blockchain state
3. Writes the genesis block to the chain database
4. Sets up the initial account balances (from `alloc` field)
5. Configures the consensus engine (Clique PoA)
6. Sets up the validator list (from `extraData` field)

---

## Verification

After initialization, verify the setup:

### Check Genesis Block

**Windows:**
```bash
geth attach http://127.0.0.1:8545
> eth.getBlock(0)
```

**Linux/Mac:**
```bash
geth attach http://127.0.0.1:8545
> eth.getBlock(0)
```

This should show the genesis block with your configuration.

### Check Chain ID

```bash
geth attach http://127.0.0.1:8545
> eth.chainId
```

Should return: `1515`

### Check Validators

```bash
geth attach http://127.0.0.1:8545
> clique.getSigners()
```

Should return an array with your two validator addresses.

---

## Troubleshooting

### Error: "genesis.json: no such file or directory"

**Problem:** The genesis.json file path is incorrect.

**Solution:**
- If running from root: Use `genesis.json`
- If running from validator directory: Use `../genesis.json`
- Verify the file exists: `ls genesis.json` (Linux/Mac) or `dir genesis.json` (Windows)

### Error: "Fatal: Failed to write genesis block: database already contains an incompatible genesis block"

**Problem:** The data directory already contains blockchain data from a previous initialization.

**Solution:** Delete the existing data and reinitialize:

**Windows:**
```bash
rmdir /s validator1\data\geth
rmdir /s validator2\data\geth
geth init --datadir .\validator1\data genesis.json
geth init --datadir .\validator2\data genesis.json
```

**Linux/Mac:**
```bash
rm -rf validator1/data/geth
rm -rf validator2/data/geth
geth init --datadir ./validator1/data genesis.json
geth init --datadir ./validator2/data genesis.json
```

**Note:** This will delete all blockchain data. Keystore files (accounts) are preserved.

### Error: "Fatal: invalid genesis file: invalid extraData"

**Problem:** The `extraData` field in `genesis.json` is incorrectly formatted.

**Solution:**
1. Verify validator addresses are correct (40 hex characters each, no 0x prefix)
2. Ensure the format is: `0x` + 64 zeros + validator1_address + validator2_address
3. Run `python update-genesis.py` to auto-generate the correct format

### Error: "Fatal: invalid genesis file: invalid chain ID"

**Problem:** Chain ID mismatch or invalid format.

**Solution:**
- Verify `chainId` in `genesis.json` is set to `1515`
- Ensure it's a number, not a string: `"chainId": 1515` (not `"chainId": "1515"`)

---

## Important Notes

1. **Both validators must use the same genesis.json** - They must be initialized with identical genesis configurations.

2. **Initialize before starting nodes** - Always initialize the blockchain before starting the validator nodes.

3. **Genesis.json must be finalized** - Ensure `genesis.json` has the correct validator addresses in `extraData` before initializing. If you change `genesis.json` after initialization, you must delete the data directories and reinitialize.

4. **Keystore files are preserved** - Initialization only affects the blockchain data (`geth/` subdirectory), not the keystore files containing your accounts.

5. **One-time operation** - Initialization only needs to be done once per validator. After initialization, you can start the nodes multiple times without re-initializing.

---

## Next Steps

After successful initialization:

1. **Start Validator 1:**
   ```bash
   cd validator1
   ./start-validator.sh    # Linux/Mac
   # or
   start-validator.bat     # Windows
   ```

2. **Start Validator 2** (in a separate terminal):
   ```bash
   cd validator2
   ./start-validator.sh    # Linux/Mac
   # or
   start-validator.bat     # Windows
   ```

3. **Verify the network is running:**
   - Check block production: `geth attach http://127.0.0.1:8545` then `eth.blockNumber`
   - Check validators: `clique.getSigners()`
   - Check peer connections: `admin.peers`

---

## Quick Reference

### Windows (from root):
```bash
geth init --datadir .\validator1\data genesis.json
geth init --datadir .\validator2\data genesis.json
```

### Linux/Mac (from root):
```bash
geth init --datadir ./validator1/data genesis.json
geth init --datadir ./validator2/data genesis.json
```
