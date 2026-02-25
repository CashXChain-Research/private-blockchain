#!/bin/bash

# Start Validator 1 Node
# This script starts the first validator node with Clique PoA consensus

# Get the validator account address (first account in keystore)
VALIDATOR_ADDRESS=$(geth account list --datadir ./validator1/data | head -n 1 | awk '{print $3}' | tr -d '{' | tr -d '}')

echo "Starting Validator 1 with address: $VALIDATOR_ADDRESS"
echo "Network ID: 1515"
echo "Block time: 5 seconds"
echo ""

# Start the node
geth \
  --datadir ./validator1/data \
  --networkid 1515 \
  --http \
  --http.addr "127.0.0.1" \
  --http.port 8545 \
  --http.api "eth,net,web3,personal,miner,admin" \
  --http.corsdomain "*" \
  --ws \
  --ws.addr "127.0.0.1" \
  --ws.port 8546 \
  --ws.api "eth,net,web3,personal,miner,admin" \
  --ws.origins "*" \
  --port 30303 \
  --nodiscover \
  --allow-insecure-unlock \
  --unlock "$VALIDATOR_ADDRESS" \
  --password ./password.txt \
  --mine \
  --miner.etherbase "$VALIDATOR_ADDRESS" \
  --authrpc.addr "127.0.0.1" \
  --authrpc.port 8551 \
  --authrpc.vhosts "localhost" \
  --verbosity 3
