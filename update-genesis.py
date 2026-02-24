#!/usr/bin/env python3
"""
Script to automatically update genesis.json with validator addresses.
This script reads validator addresses and updates the extraData field.
"""

import json
import subprocess
import sys
import os

def get_validator_address(datadir):
    """Get the first validator address from the keystore."""
    try:
        # Use full path to geth for Windows compatibility
        geth_path = r'C:\Program Files\Geth\geth.exe'
        result = subprocess.run(
            [geth_path, 'account', 'list', '--datadir', datadir],
            capture_output=True,
            text=True,
            check=True
        )
        
        # Parse the output to get the first account address
        lines = result.stdout.strip().split('\n')
        for line in lines:
            if 'Account' in line and '{' in line:
                # Extract address between { and }
                start = line.find('{') + 1
                end = line.find('}')
                if start > 0 and end > start:
                    return line[start:end]
        
        return None
    except Exception as e:
        print(f"Error getting validator address: {e}")
        return None

def update_genesis_json():
    """Update genesis.json with validator addresses in extraData."""
    
    # Get validator addresses
    print("Getting Validator 1 address...")
    validator1 = get_validator_address('./validator1/data')
    if not validator1:
        print("Error: Could not get Validator 1 address")
        return False
    
    print("Getting Validator 2 address...")
    validator2 = get_validator_address('./validator2/data')
    if not validator2:
        print("Error: Could not get Validator 2 address")
        return False
    
    print(f"Validator 1: {validator1}")
    print(f"Validator 2: {validator2}")
    
    # Remove 0x prefix if present
    val1_clean = validator1.replace('0x', '')
    val2_clean = validator2.replace('0x', '')
    
    # Create extraData: 32 bytes of zeros + validator addresses
    extra_data = "0x" + "0" * 64 + val1_clean + val2_clean
    
    print(f"\nGenerated extraData: {extra_data}")
    
    # Read current genesis.json
    try:
        with open('genesis.json', 'r') as f:
            genesis = json.load(f)
    except Exception as e:
        print(f"Error reading genesis.json: {e}")
        return False
    
    # Update extraData
    genesis['extraData'] = extra_data
    
    # Write back to file
    try:
        with open('genesis.json', 'w') as f:
            json.dump(genesis, f, indent=2)
        print("\n✓ Successfully updated genesis.json with validator addresses")
        return True
    except Exception as e:
        print(f"Error writing genesis.json: {e}")
        return False

if __name__ == '__main__':
    if not os.path.exists('genesis.json'):
        print("Error: genesis.json not found")
        sys.exit(1)
    
    if update_genesis_json():
        print("\nNext step: Re-initialize the blockchain:")
        print("  geth init --datadir ./validator1/data genesis.json")
        print("  geth init --datadir ./validator2/data genesis.json")
    else:
        sys.exit(1)
