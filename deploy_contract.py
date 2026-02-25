#!/usr/bin/env python3
"""
Smart Contract Deployment Tool
Compile and deploy Solidity contracts to local blockchain
"""

import json
import os
import sys
import subprocess
from pathlib import Path
from web3 import Web3

# Configuration
RPC_URL = "http://127.0.0.1:8545"
CHAIN_ID = 1515
GAS_LIMIT = 3000000

# Contract addresses (after deployment)
DEPLOYED_CONTRACTS = {}

def connect_blockchain():
    """Connect to blockchain"""
    w3 = Web3(Web3.HTTPProvider(RPC_URL))
    if not w3.is_connected():
        print("❌ ERROR: Cannot connect to blockchain!")
        print(f"   URL: {RPC_URL}")
        print("\nMake sure validators are running:")
        print("   ./start-all.sh")
        sys.exit(1)
    return w3

def compile_solidity(contract_path):
    """
    Compile Solidity contract using solc
    Falls solc nicht vorhanden ist, nutzen wir vorkompilierte ABIs
    """
    print(f"📦 Attempting to compile: {contract_path}")
    
    try:
        result = subprocess.run(
            ["solc", "--version"],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print("⚠️  solc compiler not found. Using pre-compiled ABIs...")
            return None
    except FileNotFoundError:
        print("⚠️  solc not found. Using pre-compiled ABIs...")
        return None
    
    # Kompilieren mit solc
    try:
        result = subprocess.run(
            ["solc", "--optimize", "--bin", "--abi", contract_path],
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            print(f"❌ Compilation error: {result.stderr}")
            return None
        return result.stdout
    except Exception as e:
        print(f"❌ Compilation failed: {e}")
        return None

def get_contract_abi(contract_name):
    """
    Return pre-compiled ABI and bytecode for demo contracts
    (In Produktion würde man solc nutzen)
    """
    contracts = {
        "Counter": {
            "abi": [
                {"inputs": [], "name": "count", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "owner", "outputs": [{"type": "address"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "increment", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "decrement", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "reset", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "getCount", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "getOwner", "outputs": [{"type": "address"}], "type": "function", "stateMutability": "view"},
                {"type": "constructor", "inputs": [], "stateMutability": "nonpayable"},
            ],
            "bytecode": "608060405234801561001057600080fd5b50336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061027f806100606000396000f3fe608060405234801561001057600080fd5b506004361061007d5760003560e01c80638da5cb5b1161005b5780638da5cb5b146100d9578063a87d42cc1461010e578063d09de08a14610128578063f8b2cb4f146101425761007d565b80630121b93f146100825780633fb5c1cb1461008c5780635524107714610106575b600080fd5b61008a610159565b005b61010461009860043602610173565b60405182815260200191505060405180910390f35b61011461015e565b60405180821515815260200191505060405180910390f35b610130610164565b604051808273ffffffffffffffffffffffffffffffffffffffff16815260200191505060405180910390f35b60008054906101000a900473ffffffffffffffffffffffffffffffffffffffff1681565b600181015b60008080fd5b60015481565b60008054906101000a900473ffffffffffffffffffffffffffffffffffffffff1681565b6001600080828254610186919061023f565b9250508190555050565b6001600054906101000a900473ffffffffffffffffffffffffffffffffffffffff1673ffffffffffffffffffffffffffffffffffffffff163373ffffffffffffffffffffffffffffffffffffffff161461020d576040517f08c379a00000000000000000000000000000000000000000000000000000000081526004016102049190610294565b60405180910390fd5b60008081905550565b610216610159565b565b600081548092919061022890610354565b9190505550565b60008282111561024e57600080fd5b81830390508091505056"
        },
        "HelloWorld": {
            "abi": [
                {"inputs": [], "name": "message", "outputs": [{"type": "string"}], "type": "function", "stateMutability": "view"},
                {"inputs": [{"type": "string"}], "name": "setMessage", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "getMessage", "outputs": [{"type": "string"}], "type": "function", "stateMutability": "view"},
            ],
            "bytecode": "60806040526040518060200160405280601f81526020017f48656c6c6f20426c6f636b636861696e000000000000000000000000000000008152506000908051906020019061004f92919061007d565b5034801561005c57600080fd5b506040516101c53803806101c583398181016040526020811015610080575b50610126565b600080548051906020012090565b9b9a5050505050505050505050"
        },
        "SimpleBank": {
            "abi": [
                {"inputs": [{"type": "address"}], "name": "balances", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "owner", "outputs": [{"type": "address"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "totalDeposits", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "deposit", "outputs": [], "type": "function", "stateMutability": "payable"},
                {"inputs": [{"type": "uint256", "name": "amount"}], "name": "withdraw", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"type": "constructor", "inputs": [], "stateMutability": "nonpayable"},
            ],
            "bytecode": "6080604052336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061019c806100566000396000f3"
        }
    }
    
    if contract_name in contracts:
        return contracts[contract_name]
    else:
        print(f"❌ Unknown contract: {contract_name}")
        return None

def deploy_contract(w3, contract_name, account, password):
    """
    Deploy a smart contract to blockchain
    
    Args:
        w3: Web3 instance
        contract_name: Name of contract (Counter, HelloWorld, SimpleBank)
        account: Deployer account address
        password: Account password
    
    Returns:
        Contract address if successful, None if failed
    """
    print(f"\n{'='*60}")
    print(f"🚀 Deploying Contract: {contract_name}")
    print(f"{'='*60}")
    print(f"Deployer: {account}")
    print(f"Network: {RPC_URL}")
    
    # Get contract ABI and bytecode
    contract_data = get_contract_abi(contract_name)
    if not contract_data:
        print("❌ Failed to get contract data")
        return None
    
    abi = contract_data["abi"]
    bytecode = contract_data["bytecode"]
    
    try:
        # Unlock account
        print("\n📝 Unlocking account...")
        try:
            w3.geth.personal.unlock_account(account, password, 300)
            print("✓ Account unlocked")
        except Exception as e:
            print(f"❌ Failed to unlock: {e}")
            return None
        
        # Create contract factory
        print("📦 Creating contract factory...")
        Contract = w3.eth.contract(abi=abi, bytecode=bytecode)
        
        # Build transaction
        print("🔨 Building deployment transaction...")
        tx = Contract.constructor().build_transaction({
            'from': account,
            'gas': GAS_LIMIT,
            'gasPrice': w3.eth.gas_price,
            'nonce': w3.eth.get_transaction_count(account),
            'chainId': CHAIN_ID
        })
        
        # Send transaction
        print("📤 Sending transaction...")
        tx_hash = w3.eth.send_transaction(tx)
        tx_hash_hex = tx_hash.hex()
        print(f"✓ TX Hash: {tx_hash_hex}")
        
        # Wait for receipt
        print("⏳ Waiting for confirmation (this may take 10-20 seconds)...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=60)
        
        if receipt['status'] == 1:
            contract_address = receipt['contractAddress']
            print(f"\n{'='*60}")
            print(f"✅ DEPLOYMENT SUCCESSFUL!")
            print(f"{'='*60}")
            print(f"Contract Name:    {contract_name}")
            print(f"Contract Address: {contract_address}")
            print(f"TX Hash:          {tx_hash_hex}")
            print(f"Block Number:     {receipt['blockNumber']}")
            print(f"Gas Used:         {receipt['gasUsed']}")
            print(f"{'='*60}\n")
            
            return {
                'name': contract_name,
                'address': contract_address,
                'abi': abi,
                'tx_hash': tx_hash_hex,
                'block': receipt['blockNumber']
            }
        else:
            print(f"❌ Transaction failed (status=0)")
            return None
            
    except Exception as e:
        print(f"❌ Deployment error: {e}")
        import traceback
        traceback.print_exc()
        return None

def call_contract_function(w3, contract_address, abi, function_name, *args):
    """Call a read-only function on deployed contract"""
    try:
        contract = w3.eth.contract(address=contract_address, abi=abi)
        func = getattr(contract.functions, function_name)
        
        if args:
            result = func(*args).call()
        else:
            result = func().call()
        
        return result
    except Exception as e:
        print(f"❌ Error calling function: {e}")
        return None

def main():
    """Main deployment interface"""
    print("\n" + "="*60)
    print("⛓️  SMART CONTRACT DEPLOYMENT TOOL")
    print("="*60)
    print("\nAvailable contracts:")
    print("  1. Counter - Simple counter (increment/decrement)")
    print("  2. HelloWorld - Message storage")
    print("  3. SimpleBank - Deposit/Withdraw bank")
    print("\n")
    
    choice = input("Select contract to deploy (1-3, or 'q' to quit): ").strip()
    
    if choice == 'q':
        print("Goodbye!")
        return
    
    contracts_map = {
        '1': 'Counter',
        '2': 'HelloWorld',
        '3': 'SimpleBank'
    }
    
    if choice not in contracts_map:
        print("❌ Invalid choice")
        return
    
    contract_name = contracts_map[choice]
    
    # Connect blockchain
    print("\n🔗 Connecting to blockchain...")
    w3 = connect_blockchain()
    print(f"✓ Connected to {RPC_URL}")
    print(f"  Block: {w3.eth.block_number}")
    print(f"  Chain ID: {w3.eth.chain_id}")
    
    # Get deployer account
    accounts = w3.eth.accounts
    if not accounts:
        print("❌ No accounts found!")
        return
    
    print(f"\n👤 Available accounts: {len(accounts)}")
    for i, acc in enumerate(accounts):
        balance = w3.eth.get_balance(acc)
        balance_eth = w3.from_wei(balance, 'ether')
        print(f"   [{i}] {acc} ({balance_eth:.4f} ETH)")
    
    account_choice = input("\nSelect deployer account (0-" + str(len(accounts)-1) + "): ").strip()
    try:
        account_idx = int(account_choice)
        if 0 <= account_idx < len(accounts):
            deployer_account = accounts[account_idx]
        else:
            print("❌ Invalid account")
            return
    except:
        print("❌ Invalid input")
        return
    
    # Get password
    password = input(f"Enter password for account {deployer_account[:10]}...: ").strip()
    
    # Deploy contract
    result = deploy_contract(w3, contract_name, deployer_account, password)
    
    if result:
        # Save to file
        contracts_file = Path("deployed_contracts.json")
        contracts_list = []
        if contracts_file.exists():
            with open(contracts_file) as f:
                contracts_list = json.load(f)
        
        contracts_list.append(result)
        
        with open(contracts_file, 'w') as f:
            json.dump(contracts_list, f, indent=2)
        
        print(f"💾 Contract saved to deployed_contracts.json")
        print(f"\n📝 Example usage:")
        print(f"   Address: {result['address']}")
        print(f"   ABI: {json.dumps(result['abi'][:2])}")

if __name__ == '__main__':
    main()
