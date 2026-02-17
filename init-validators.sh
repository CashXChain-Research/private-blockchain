#!/bin/bash

# Script to initialize validator accounts and blockchain
# This script creates accounts for both validators and initializes the blockchain

echo "=== Initializing Validator 1 ==="
# Create account for validator 1
# The account address will be displayed - save it to account.txt
geth account new --datadir ./validator1/data --password ./validator1/password.txt

echo ""
echo "=== Initializing Validator 2 ==="
# Create account for validator 2
geth account new --datadir ./validator2/data --password ./validator2/password.txt

echo ""
echo "=== Initializing Blockchain with Genesis ==="
# Initialize blockchain with genesis.json for validator 1
geth init --datadir ./validator1/data ../genesis.json

# Initialize blockchain with genesis.json for validator 2
geth init --datadir ./validator2/data ../genesis.json

echo ""
echo "=== Initialization Complete ==="
echo "Please note the account addresses above and update the genesis.json"
echo "with the validator addresses in the 'extraData' field."
