#!/bin/bash

# Start Validator 2 Node
# This script starts the second validator node with Clique PoA consensus

# Get the validator account address (first account in keystore)
VALIDATOR_ADDRESS=$(geth account list --datadir ./validator2/data | head -n 1 | awk '{print $3}' | tr -d '{' | tr -d '}')

echo "Starting Validator 2 with address: $VALIDATOR_ADDRESS"
echo "Network ID: 1515"
echo "Block time: 5 seconds"
echo ""

# Start the node
geth \
  --datadir ./validator2/data \
  --networkid 1515 \
  --http \
  --http.addr "127.0.0.1" \
  --http.port 8547 \
  --http.api "eth,net,web3,personal,miner,admin" \
  --http.corsdomain "*" \
  --ws \
  --ws.addr "127.0.0.1" \
  --ws.port 8548 \
  --ws.api "eth,net,web3,personal,miner,admin" \
  --ws.origins "*" \
  --port 30304 \
  --nodiscover \
  --allow-insecure-unlock \
  --unlock "$VALIDATOR_ADDRESS" \
  --password ./password.txt \
  --mine \
  --miner.etherbase "$VALIDATOR_ADDRESS" \
  --authrpc.addr "127.0.0.1" \
  --authrpc.port 8552 \
  --authrpc.vhosts "localhost" \
  --verbosity 3
