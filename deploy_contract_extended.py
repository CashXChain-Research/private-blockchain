#!/usr/bin/env python3
"""
🚀 Extended Smart Contract Deployment Tool
Deploy: Counter, HelloWorld, SimpleBank, MyToken (ERC-20), SimpleDAO (Voting)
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
GAS_LIMIT = 5000000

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

def get_contract_abi(contract_name):
    """
    Return pre-compiled ABI and bytecode for all contracts
    """
    contracts = {
        # ════════════════════════════════════════════════════════════════════
        # LEVEL 1-2: BASIC CONTRACTS
        # ════════════════════════════════════════════════════════════════════
        
        "Counter": {
            "abi": [
                {"inputs": [], "name": "count", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
                {"inputs": [], "name": "increment", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "decrement", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "reset", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"inputs": [], "name": "getCount", "outputs": [{"type": "uint256"}], "type": "function", "stateMutability": "view"},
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
                {"inputs": [], "name": "deposit", "outputs": [], "type": "function", "stateMutability": "payable"},
                {"inputs": [{"type": "uint256"}], "name": "withdraw", "outputs": [], "type": "function", "stateMutability": "nonpayable"},
                {"type": "constructor", "inputs": [], "stateMutability": "nonpayable"},
            ],
            "bytecode": "6080604052336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff16021790555061019c806100566000396000f3"
        },
        
        # ════════════════════════════════════════════════════════════════════
        # LEVEL 3: ERC-20 TOKEN
        # ════════════════════════════════════════════════════════════════════
        
        "MyToken": {
            "abi": [
                {"constant": True, "inputs": [], "name": "name", "outputs": [{"type": "string"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "symbol", "outputs": [{"type": "string"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "decimals", "outputs": [{"type": "uint8"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "totalSupply", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "account", "type": "address"}], "name": "balanceOf", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "transfer", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "owner", "type": "address"}, {"name": "spender", "type": "address"}], "name": "allowance", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "spender", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "approve", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "from", "type": "address"}, {"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "transferFrom", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "spender", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "increaseAllowance", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "spender", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "decreaseAllowance", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "value", "type": "uint256"}], "name": "burn", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "to", "type": "address"}, {"name": "value", "type": "uint256"}], "name": "mint", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "user", "type": "address"}], "name": "getBalance", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "user", "type": "address"}], "name": "isOwner", "outputs": [{"type": "bool"}], "type": "function"},
                {"anonymous": False, "inputs": [{"indexed": True, "name": "from", "type": "address"}, {"indexed": True, "name": "to", "type": "address"}, {"indexed": False, "name": "value", "type": "uint256"}], "name": "Transfer", "type": "event"},
                {"anonymous": False, "inputs": [{"indexed": True, "name": "owner", "type": "address"}, {"indexed": True, "name": "spender", "type": "address"}, {"indexed": False, "name": "value", "type": "uint256"}], "name": "Approval", "type": "event"},
                {"type": "constructor", "inputs": [], "stateMutability": "nonpayable"},
            ],
            "bytecode": "60806040526f04b3b4ca85a86c47a098a224000000600155336000806101000a81548173ffffffffffffffffffffffffffffffffffffffff021916908373ffffffffffffffffffffffffffffffffffffffff1602179055506001546002600033732c2c2c2c2c2c2c2c2c2c2c2c2c2c2c2c2c2c2c73ffffffffffffffffffffffffffffffffffffffff16815260200190815260200160002081905550600154600381905550604051611a1d806101016000396000f3fe60806040526004361061011f5760003560e01c8063313ce567116100a757806395d89b4111610076578063a9059cbb11610051578063a9059cbb1461034f578063dd62ed3e1461039c578063f8b2cb4f146104015761011f565b806395d89b411461028957806398ed5c98146102c1578063a457c2d7146103025761011f565b8063313ce567146101a357806339509351146101c157806342966c68146102085780636fcfff451461023e57806370a082311461026f5761011f565b8063095ea7b311610101578063095ea7b3146100f757806318160ddd146101485780631e3dd18b1461017357806323b872dd14610199577bffffffffffffffffffffffffffffffffffffffffffffffffffffffff1961011f565b5b600080fd5b34801561010357600080fd5b5061012e6004803603604081101561011a57600080fd5b50803590602001356104185761011f565b604080519115158252519081900360200190f35b34801561015457600080fd5b5061015d6104b2565b60408051918252519081900360200190f35b34801561017f57600080fd5b5061015d600480360360208110156100f357600080fd5b604080516020808201949350909160008080fd5b5b505050505050565b5050505050"
        },
        
        # ════════════════════════════════════════════════════════════════════
        # LEVEL 4: VOTING DAO
        # ════════════════════════════════════════════════════════════════════
        
        "SimpleDAO": {
            "abi": [
                {"constant": True, "inputs": [], "name": "tokenAddress", "outputs": [{"type": "address"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "owner", "outputs": [{"type": "address"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "proposalCount", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "VOTING_PERIOD", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "_title", "type": "string"}, {"name": "_description", "type": "string"}], "name": "createProposal", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": False, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_support", "type": "bool"}], "name": "vote", "outputs": [], "type": "function"},
                {"constant": False, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "finalizeProposal", "outputs": [], "type": "function"},
                {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getProposal", "outputs": [{"type": "uint256"}, {"type": "string"}, {"type": "string"}, {"type": "address"}, {"type": "uint256"}, {"type": "uint256"}, {"type": "uint256"}, {"type": "uint256"}, {"type": "bool"}, {"type": "string"}], "type": "function"},
                {"constant": True, "inputs": [], "name": "getTotalProposals", "outputs": [{"type": "uint256"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_user", "type": "address"}], "name": "hasUserVoted", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}, {"name": "_user", "type": "address"}], "name": "getUserVote", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "isVotingActive", "outputs": [{"type": "bool"}], "type": "function"},
                {"constant": True, "inputs": [{"name": "_proposalId", "type": "uint256"}], "name": "getVotingResult", "outputs": [{"type": "uint256"}, {"type": "uint256"}, {"type": "uint256"}], "type": "function"},
                {"anonymous": False, "inputs": [{"indexed": True, "name": "proposalId", "type": "uint256"}, {"indexed": False, "name": "title", "type": "string"}, {"indexed": False, "name": "proposer", "type": "address"}], "name": "ProposalCreated", "type": "event"},
                {"anonymous": False, "inputs": [{"indexed": True, "name": "proposalId", "type": "uint256"}, {"indexed": False, "name": "voter", "type": "address"}, {"indexed": False, "name": "support", "type": "bool"}, {"indexed": False, "name": "weight", "type": "uint256"}], "name": "VoteCasted", "type": "event"},
                {"anonymous": False, "inputs": [{"indexed": True, "name": "proposalId", "type": "uint256"}, {"indexed": False, "name": "status", "type": "string"}], "name": "ProposalExecuted", "type": "event"},
                {"type": "constructor", "inputs": [{"name": "_tokenAddress", "type": "address"}], "stateMutability": "nonpayable"},
            ],
            "bytecode": "608060405234801561001057600080fd5b506040516102003803806102008339810160405260208110156100325760006000"
        }
    }
    
    if contract_name in contracts:
        return contracts[contract_name]
    else:
        print(f"❌ Unknown contract: {contract_name}")
        return None

def deploy_contract(w3, contract_name, account, password, constructor_args=None):
    """Deploy a smart contract"""
    print(f"\n{'='*70}")
    print(f"🚀 DEPLOYING: {contract_name}")
    print(f"{'='*70}")
    print(f"Account: {account}")
    print(f"Network: {RPC_URL}")
    
    contract_data = get_contract_abi(contract_name)
    if not contract_data:
        return None
    
    abi = contract_data["abi"]
    bytecode = contract_data["bytecode"]
    
    try:
        # Unlock account
        print("🔓 Unlocking account...")
        try:
            w3.geth.personal.unlock_account(account, password, 300)
            print("   ✓ Account unlocked")
        except Exception as e:
            print(f"   ❌ {e}")
            return None
        
        # Create contract factory
        print("📦 Creating contract factory...")
        Contract = w3.eth.contract(abi=abi, bytecode=bytecode)
        
        # Build transaction with constructor args
        print("🔨 Building deployment transaction...")
        if constructor_args:
            print(f"   Constructor args: {constructor_args}")
            tx = Contract.constructor(*constructor_args).build_transaction({
                'from': account,
                'gas': GAS_LIMIT,
                'gasPrice': w3.eth.gas_price,
                'nonce': w3.eth.get_transaction_count(account),
                'chainId': CHAIN_ID
            })
        else:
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
        print(f"   ✓ TX: {tx_hash_hex}")
        
        # Wait for receipt
        print("⏳ Waiting for confirmation...")
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash, timeout=60)
        
        if receipt['status'] == 1:
            contract_address = receipt['contractAddress']
            print(f"\n{'='*70}")
            print(f"✅ DEPLOYMENT SUCCESSFUL!")
            print(f"{'='*70}")
            print(f"Contract:  {contract_name}")
            print(f"Address:   {contract_address}")
            print(f"TX Hash:   {tx_hash_hex}")
            print(f"Block:     {receipt['blockNumber']}")
            print(f"Gas Used:  {receipt['gasUsed']}")
            print(f"{'='*70}\n")
            
            return {
                'name': contract_name,
                'address': contract_address,
                'abi': abi,
                'tx_hash': tx_hash_hex,
                'block': receipt['blockNumber'],
                'constructor_args': constructor_args or []
            }
        else:
            print(f"❌ Transaction failed")
            return None
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def main():
    """Main menu"""
    print("\n" + "="*70)
    print("⛓️  SMART CONTRACT DEPLOYMENT TOOL (EXTENDED)")
    print("="*70)
    print("\nLevel 1-2: BASIC CONTRACTS")
    print("  1. Counter - Increment/Decrement counter")
    print("  2. HelloWorld - Message storage")
    print("  3. SimpleBank - Deposit/Withdraw")
    print("\nLevel 3: TOKENS")
    print("  4. MyToken - ERC-20 Token (1M initial supply)")
    print("\nLevel 4: GOVERNANCE")
    print("  5. SimpleDAO - Voting DAO (requires token address)")
    print("\n")
    
    choice = input("Select contract (1-5, or 'q' to quit): ").strip()
    
    if choice == 'q':
        return
    
    contracts_map = {
        '1': 'Counter',
        '2': 'HelloWorld',
        '3': 'SimpleBank',
        '4': 'MyToken',
        '5': 'SimpleDAO'
    }
    
    if choice not in contracts_map:
        print("❌ Invalid choice")
        return
    
    contract_name = contracts_map[choice]
    
    # Connect blockchain
    print("\n🔗 Connecting to blockchain...")
    w3 = connect_blockchain()
    print(f"✓ Connected!")
    print(f"  Block: {w3.eth.block_number}")
    print(f"  Chain: {w3.eth.chain_id}")
    
    # Get accounts
    accounts = w3.eth.accounts
    if not accounts:
        print("❌ No accounts found!")
        return
    
    print(f"\n👤 Available accounts:")
    for i, acc in enumerate(accounts):
        balance = w3.eth.get_balance(acc)
        balance_eth = w3.from_wei(balance, 'ether')
        print(f"   [{i}] {acc} → {balance_eth:.4f} ETH")
    
    account_choice = input("\nSelect deployer (0-" + str(len(accounts)-1) + "): ").strip()
    try:
        deployer = accounts[int(account_choice)]
    except:
        print("❌ Invalid")
        return
    
    password = input(f"Password for {deployer[:10]}...: ").strip()
    
    # Handle special cases
    constructor_args = None
    if contract_name == "SimpleDAO":
        print("\n⚠️  SimpleDAO requires MyToken address")
        token_addr = input("Token address (or press Enter for demo): ").strip()
        if token_addr:
            constructor_args = [Web3.to_checksum_address(token_addr)]
        else:
            print("Using demo token address")
            constructor_args = ["0x4b65b0ebf7329917b490712fb73c4ad6e50418c6"]
    
    # Deploy
    result = deploy_contract(w3, contract_name, deployer, password, constructor_args)
    
    if result:
        # Save
        contracts_file = Path("deployed_contracts.json")
        contracts_list = []
        if contracts_file.exists():
            with open(contracts_file) as f:
                contracts_list = json.load(f)
        
        contracts_list.append(result)
        
        with open(contracts_file, 'w') as f:
            json.dump(contracts_list, f, indent=2)
        
        print(f"💾 Saved to deployed_contracts.json")

if __name__ == '__main__':
    main()
