# Private Ethereum Proof-of-Authority (PoA) Blockchain

A minimal private Ethereum blockchain setup using Geth with Clique consensus algorithm. This setup runs locally with 2 validators and a configurable block time of 5 seconds.

## Overview

This setup creates a private Ethereum network using:
- **Geth** (Go Ethereum client)
- **Clique consensus** (Proof-of-Authority)
- **2 Validators** for block production
- **5-second block time** (configurable in genesis.json)
- **Network ID**: 1515

## Prerequisites

- [Geth](https://geth.ethereum.org/) installed and available in your PATH
- Windows or Linux/MacOS environment
- At least 2GB free disk space

## Project Structure

```
private-blockchain/
├── genesis.json              # Genesis block configuration
├── init-validators.sh        # Linux/Mac initialization script
├── init-validators.bat       # Windows initialization script
├── setup-network.sh          # Linux/Mac network setup script
├── setup-network.bat         # Windows network setup script
├── update-genesis.py         # Python script to auto-update genesis.json
├── validator1/               # Validator 1 directory
│   ├── data/                 # Blockchain data (created after init)
│   ├── password.txt          # Account password
│   ├── account.txt           # Account information (placeholder)
│   ├── start-validator.sh   # Linux/Mac startup script
│   └── start-validator.bat  # Windows startup script
└── validator2/               # Validator 2 directory
    ├── data/                 # Blockchain data (created after init)
    ├── password.txt          # Account password
    ├── account.txt           # Account information (placeholder)
    ├── start-validator.sh    # Linux/Mac startup script
    └── start-validator.bat   # Windows startup script
```

## Setup Instructions

### Step 0: Create Validator Accounts

**First-time setup:** Create validator accounts before initializing the blockchain.

**Quick Start:**
```bash
# Create Validator 1
geth account new --datadir ./validator1/data --password ./validator1/password.txt

# Create Validator 2
geth account new --datadir ./validator2/data --password ./validator2/password.txt
```

**For detailed step-by-step instructions with exact commands, see [CREATE_VALIDATORS.md](CREATE_VALIDATORS.md)**

### Step 1: Initialize Validators

**On Windows:**
```bash
init-validators.bat
```

**On Linux/Mac:**
```bash
chmod +x init-validators.sh
./init-validators.sh
```

This script will:
- Create accounts for both validators
- Initialize the blockchain with the genesis configuration
- Display the account addresses (save these!)

### Step 2: Configure Genesis with Validator Addresses

After initialization, you need to update `genesis.json` with the validator addresses in the `extraData` field.

**Option A: Automatic Update (Recommended)**

If you have Python installed, use the automated script:

```bash
python update-genesis.py
```

This script will automatically:
- Read validator addresses from the keystores
- Generate the `extraData` field
- Update `genesis.json` with the correct configuration

**Option B: Manual Update**

**On Windows:**
```bash
setup-network.bat
```

**On Linux/Mac:**
```bash
chmod +x setup-network.sh
./setup-network.sh
```

This script will generate the `extraData` field needed for Clique consensus. Copy the output and manually add it to `genesis.json`:

```json
{
  "config": {
    ...
  },
  "extraData": "0x0000000000000000000000000000000000000000000000000000000000000000<validator1_address><validator2_address>",
  ...
}
```

**Important:** The `extraData` format is:
- 32 bytes of zeros (64 hex characters)
- Validator 1 address (40 hex characters, no 0x prefix)
- Validator 2 address (40 hex characters, no 0x prefix)

### Step 3: Re-initialize Blockchain

After updating `genesis.json`, you need to re-initialize both validators:

**On Windows:**
```bash
geth init --datadir .\validator1\data genesis.json
geth init --datadir .\validator2\data genesis.json
```

**On Linux/Mac:**
```bash
geth init --datadir ./validator1/data genesis.json
geth init --datadir ./validator2/data genesis.json
```

### Step 4: Start Validators

Open two terminal windows/tabs.

**Terminal 1 - Start Validator 1:**

**On Windows:**
```bash
cd validator1
start-validator.bat
```

**On Linux/Mac:**
```bash
cd validator1
chmod +x start-validator.sh
./start-validator.sh
```

**Terminal 2 - Start Validator 2:**

**On Windows:**
```bash
cd validator2
start-validator.bat
```

**On Linux/Mac:**
```bash
cd validator2
chmod +x start-validator.sh
./start-validator.sh
```

### Step 5: Connect Validators (Optional)

If the validators don't automatically connect, you can manually connect them:

1. Get the enode address from Validator 1 (check the console output)
2. In Validator 2's console, run:
   ```javascript
   admin.addPeer("enode://<validator1_enode>@127.0.0.1:30303")
   ```

## Configuration Details

### Genesis Configuration

- **Chain ID**: 1515
- **Consensus**: Clique (PoA)
- **Block Time**: 5 seconds (configured in `clique.period`)
- **Epoch**: 30000 blocks (validator list refresh interval)
- **Gas Limit**: 8,000,000
- **Difficulty**: 1 (not used in PoA, but required)

### Validator Configuration

**Validator 1:**
- HTTP RPC: `http://127.0.0.1:8545`
- WebSocket: `ws://127.0.0.1:8546`
- P2P Port: 30303

**Validator 2:**
- HTTP RPC: `http://127.0.0.1:8547`
- WebSocket: `ws://127.0.0.1:8548`
- P2P Port: 30304

## Usage Examples

### Check Block Number
```bash
geth attach http://127.0.0.1:8545
> eth.blockNumber
```

### Send Transaction
```bash
geth attach http://127.0.0.1:8545
> personal.unlockAccount(eth.accounts[0], "validator1", 0)
> eth.sendTransaction({from: eth.accounts[0], to: "0x...", value: web3.toWei(1, "ether")})
```

### Check Validators
```bash
geth attach http://127.0.0.1:8545
> clique.getSigners()
```

### Check Pending Transactions
```bash
geth attach http://127.0.0.1:8545
> txpool.status
```

## Customization

### Change Block Time

Edit `genesis.json` and modify the `period` value in the `clique` section:
```json
"clique": {
  "period": 5,  // Change this to desired block time in seconds
  "epoch": 30000
}
```

Then re-initialize both validators.

### Add More Validators

1. Create additional validator directories (validator3, validator4, etc.)
2. Create accounts for new validators
3. Update `genesis.json` `extraData` field to include new validator addresses
4. Re-initialize all validators

## Troubleshooting

### Validators Not Producing Blocks

- Ensure both validators are running
- Check that `extraData` in genesis.json includes both validator addresses
- Verify validators are connected (check peer count)
- Check that accounts are unlocked and mining is enabled

### Connection Issues

- Ensure firewalls allow ports 30303, 30304, 8545, 8547
- Check that validators are on the same network
- Manually add peers using `admin.addPeer()`

### Reset Blockchain

To start fresh:
```bash
# Remove blockchain data
rm -rf validator1/data validator2/data  # Linux/Mac
rmdir /s validator1\data validator2\data  # Windows

# Re-run initialization
```

## Security Notes

⚠️ **This setup is for development/testing only!**

- Passwords are stored in plain text
- Accounts are automatically unlocked
- No network security measures
- Do NOT use in production environments

## Additional Resources

- [Geth Documentation](https://geth.ethereum.org/docs)
- [Clique Consensus](https://github.com/ethereum/EIPs/issues/225)
- [Private Network Guide](https://geth.ethereum.org/docs/getting-started/dev-mode)

## License

See LICENSE file for details.
