#!/bin/bash

# Setup script to configure the network after account creation
# This script helps you update genesis.json with validator addresses

echo "=== Network Setup Script ==="
echo ""
echo "This script will help you configure the genesis.json with validator addresses."
echo ""

# Get validator 1 address
echo "Getting Validator 1 address..."
VALIDATOR1=$(geth account list --datadir ./validator1/data | head -n 1 | awk '{print $3}' | tr -d '{' | tr -d '}')

# Get validator 2 address
echo "Getting Validator 2 address..."
VALIDATOR2=$(geth account list --datadir ./validator2/data | head -n 1 | awk '{print $3}' | tr -d '{' | tr -d '}')

echo ""
echo "Validator 1: $VALIDATOR1"
echo "Validator 2: $VALIDATOR2"
echo ""

# Create extraData for Clique (32 bytes of zeros + validator addresses)
# Format: 32 bytes (0x0000...0000) + validator addresses (20 bytes each, no 0x prefix)
EXTRA_DATA="0x0000000000000000000000000000000000000000000000000000000000000000"
EXTRA_DATA="${EXTRA_DATA}${VALIDATOR1#0x}"
EXTRA_DATA="${EXTRA_DATA}${VALIDATOR2#0x}"

echo "Generated extraData: $EXTRA_DATA"
echo ""
echo "Please update genesis.json with this extraData field:"
echo "\"extraData\": \"$EXTRA_DATA\""
echo ""
