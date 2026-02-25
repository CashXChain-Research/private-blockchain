#!/bin/bash
# Validator 1 Start Script for Geth 1.17+ (Linux/macOS)
# SECURITY: Uses JWT authentication and restricted CORS

DATADIR="./data"
NETWORKID="1515"
HTTP_PORT="8545"
P2P_PORT="30303"
AUTH_RPC_PORT="8551"
VALIDATOR_ADDR="0x7eA65Ee69A2042E22aBa44c931409F27216FA1ef"

# SECURITY: Check if JWT secret exists
if [ ! -f "../jwt-secret.txt" ]; then
    echo "ERROR: JWT secret not found at ../jwt-secret.txt"
    echo "The beacon client must be running first to generate the secret"
    exit 1
fi

echo "Starting Validator 1 (Port $HTTP_PORT)"
echo "SECURITY: JWT authentication enabled"
echo ""

geth \
  --syncmode full \
  --datadir "$DATADIR" \
  --networkid "$NETWORKID" \
  --http \
  --http.addr 127.0.0.1 \
  --http.port "$HTTP_PORT" \
  --http.api eth,net,web3,admin \
  --http.corsdomain "http://localhost,http://127.0.0.1" \
  --port "$P2P_PORT" \
  --authrpc.port "$AUTH_RPC_PORT" \
  --authrpc.addr 127.0.0.1 \
  --authrpc.vhosts localhost \
  --authrpc.jwtsecret="../jwt-secret.txt" \
  --ipcdisable \
  --nodiscover \
  --allow-insecure-unlock \
  --unlock "$VALIDATOR_ADDR" \
  --password ./password.txt \
  --mine \
  --miner.etherbase "$VALIDATOR_ADDR" \
  --verbosity 2

  --verbosity 3
