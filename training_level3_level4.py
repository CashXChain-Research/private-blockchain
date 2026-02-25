#!/usr/bin/env python3
"""
📝 Interactive Level 3 & 4 Training Script
Lernen Sie interaktiv Tokens und DAO zu verwenden!
"""

import json
import time
from pathlib import Path
from web3 import Web3

def connect_blockchain():
    """Connect to blockchain"""
    w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
    if not w3.is_connected():
        print("❌ Cannot connect to blockchain")
        print("   Run: ./start-all.sh")
        return None
    return w3

def load_contracts():
    """Load deployed contracts from file"""
    contracts_file = Path("deployed_contracts.json")
    if not contracts_file.exists():
        print("❌ deployed_contracts.json not found")
        print("   Run: python3 deploy_contract_extended.py")
        return None
    
    with open(contracts_file) as f:
        contracts = json.load(f)
    
    # Find MyToken and SimpleDAO
    token = None
    dao = None
    
    for contract in contracts:
        if contract['name'] == 'MyToken':
            token = contract
        elif contract['name'] == 'SimpleDAO':
            dao = contract
    
    return {'token': token, 'dao': dao}

def print_menu():
    """Print main menu"""
    print("\n" + "="*70)
    print("📚 BLOCKCHAIN TRAINING PROGRAM - Level 3 & 4")
    print("="*70)
    print("\n🎓 LESSONS:")
    print("  1. Understand ERC-20 Tokens")
    print("  2. Token Transactions")
    print("  3. Understand DAO Voting")
    print("  4. Create & Vote on Proposals")
    print("  5. Voting Analytics")
    print("\n🧪 EXERCISES:")
    print("  6. Token Distribution Simulator")
    print("  7. DAO Voting Simulation")
    print("  8. Complex Voting Scenario")
    print("\n📊 TOOLS:")
    print("  9. View Deployed Contracts")
    print("  10. Account Status")
    print("\n")

def lesson_1_erc20(w3):
    """Lesson 1: Understanding ERC-20"""
    print("\n" + "="*70)
    print("📖 LESSON 1: UNDERSTANDING ERC-20 TOKENS")
    print("="*70)
    
    print("""
What is ERC-20?
═══════════════════════════════════════════════════════════════════════════

ERC-20 is the STANDARD for creating fungible tokens on Ethereum-compatible
blockchains. Think of it like a blueprint.

Standard Functions:
─────────────────────
1. transfer()    → Send tokens to someone
2. approve()     → Allow someone to spend your tokens
3. transferFrom()→ Transfer with permission
4. balanceOf()   → Check account balance
5. totalSupply() → Total tokens in circulation

Why is it important?
────────────────────
✓ All wallets understand it
✓ All exchanges accept it
✓ All DApps can interact with it
✓ Standardized security practices

Real-world analogy:
───────────────────
ISO shipping containers - ALL shipping companies use the same dimensions
ERC-20 tokens - ALL protocols use the same interface

Example: USD Stablecoin
─────────────────────────
- Name: USD Coin
- Symbol: USDC
- Total Supply: 35+ Billion
- Each USDC = $1
- Uses: Trading, payments, savings, loans

YOUR TOKEN: MyToken (MCT)
──────────────────────────
- Name: My Crypto Token
- Symbol: MCT
- Total Supply: 1,000,000
- Decimals: 18 (like Ethereum)
- Uses: Voting, trading, rewards
""")
    
    input("Press Enter to continue...")

def lesson_2_token_transactions(w3, contracts):
    """Lesson 2: Token Transactions"""
    if not contracts or not contracts['token']:
        print("❌ MyToken not deployed")
        return
    
    print("\n" + "="*70)
    print("📖 LESSON 2: TOKEN TRANSACTIONS")
    print("="*70)
    
    print("""
Transaction Types:
═══════════════════════════════════════════════════════════════════════════

1️⃣ TRANSFER - Direct Send
──────────────────────────────
   You have 1000 tokens
   │
   └─→ transfer(alice, 100)
       │
       └─→ You: 900 tokens
       └─→ Alice: 100 tokens

   Use case: Sending tokens to someone directly


2️⃣ APPROVE + TRANSFERFROM - Conditional Send
────────────────────────────────────────────────
   You have 1000 tokens
   │
   ├─→ approve(bank, 100)
   │   "Bank, you can spend max 100 of my tokens"
   │
   └─→ bank.transferFrom(you, alice, 100)
       │
       └─→ You: 900 tokens (reduced by bank)
       └─→ Alice: 100 tokens (received via bank)

   Use case: DeFi protocols, delegated spending


3️⃣ BURN - Remove from Circulation
──────────────────────────────────
   You have 1000 tokens
   │
   └─→ burn(100)
       │
       └─→ You: 900 tokens
       └─→ Total Supply: 999,999,900 (decreased)
       └─→ Token: Permanently destroyed

   Use case: Deflationary mechanics, reducing spam


Practical Example: Payment to Store
════════════════════════════════════

Customer wants to buy coffee with MCT tokens:

    Customer               Store                Bank
       │                   │                     │
       │──transfer(100)─→  │                     │
       │               (Customer -100)          │
       │               (Store +100)             │
       │                   │                     │
       └──(paid in MCT!)──→│                     │


Advanced Example: DeFi Staking
═════════════════════════════════

User stakes MCT in a farm for rewards:

    Day 1:
    User: 1000 MCT
         │
         └─→ approve(farm, 1000)
             "Farm contract, use my tokens"
             │
             └─→ farm.stake(1000)
                 (User tokens locked in farm)
    
    Day 30:
    Farm generates rewards: +50 MCT
    User: stake(1000) + rewards(50) = 1050 MCT total
""")
    
    input("Press Enter to continue...")

def lesson_3_dao(w3):
    """Lesson 3: Understanding DAO"""
    print("\n" + "="*70)
    print("📖 LESSON 3: UNDERSTANDING DAO VOTING")
    print("="*70)
    
    print("""
What is a DAO?
══════════════════════════════════════════════════════════════════════════

DAO = Decentralized Autonomous Organization

Traditional Company         DAO
─────────────────────────────────────────
CEO makes decisions     Tokenholders vote
Centralized power       Distributed power
Boss fired you?         Vote required
Policy changes sudden   Long voting period
Opaque decisions        Blockchain transparent


Voting Mechanics:
═════════════════════════════════════════════════════════════════════════

1 Token = 1 Vote

    Scenario: DAO with 1,000,000 tokens total
    ───────────────────────────────────────────
    
    Alice:   1,000,000 tokens → 100%   voting power
    Bob:     0 tokens         → 0%     voting power
    
    Alice votes YES on "Buy Bitcoin"
    → Proposal PASSES (100% > 50% threshold)


    Better Distribution:
    ────────────────────
    Alice:   400,000 tokens → 40%     voting power
    Bob:     400,000 tokens → 40%     voting power
    Charlie: 200,000 tokens → 20%     voting power
    
    Alice + Bob vote YES, Charlie votes NO
    → YES: 80%, NO: 20%
    → Proposal PASSES (more decentralized)


Proposal Lifecycle:
═════════════════════════════════════════════════════════════════════════

1. CREATION (Anyone with 100+ tokens)
   ├─ Title: "Increase marketing budget"
   ├─ Description: Details...
   ├─ Start: Block #1000
   └─ End: Block #2000 (7 days later)
   
   Status: 🟢 ACTIVE

2. VOTING (All tokenholders)
   ├─ Alice (1M tokens) votes YES
   ├─ Bob (100k tokens) votes NO
   ├─ Charlie (50k tokens) votes YES
   │
   └─ Results so far:
      ├─ YES: 1,050,000 tokens (91%)
      ├─ NO: 100,000 tokens (9%)
      └─ Total: 1,150,000 votes
   
   Status: 🟢 ACTIVE

3. FINALIZATION (After voting ends)
   ├─ System tallies votes
   ├─ YES (1,050,000) > NO (100,000)
   │
   └─ Result: PASSED ✅
   
   Status: 🔴 FINALIZED

4. EXECUTION (Automatic or manual)
   ├─ If proposal passed: Execute action
   ├─ If proposal failed: Discard
   │
   └─ Status: ✅ EXECUTED

Real-world DAO Examples:
═════════════════════════════════════════════════════════════════════════

1. MakerDAO
   ├─ Governs: DAI stablecoin
   ├─ Token: MKR
   ├─ Voting on: Interest rates, risk parameters
   ├─ Treasury: $500M+ in assets
   └─ Members: 10,000+

2. Uniswap
   ├─ Governs: DEX protocol
   ├─ Token: UNI
   ├─ Voting on: Fee tiers, feature releases
   ├─ Treasury: $3B+ in assets
   └─ Members: 100,000+

3. Aave
   ├─ Governs: Lending protocol
   ├─ Token: AAVE
   ├─ Voting on: Reserve risk parameters
   ├─ Treasury: $1B+ in assets
   └─ Members: 50,000+


Your SimpleDAO:
═════════════════════════════════════════════════════════════════════════

- Simplistic governance model
- 1 MCT token = 1 vote
- 7 day voting period
- Simple YES/NO voting
- Quorum: Simple majority

Roadmap for advanced DAO:
────────────────────────
Level 5: Weighted voting (tokens weighted by age)
Level 6: Multi-choice voting (not just YES/NO)
Level 7: Timelock execution (proposal delay)
Level 8: Delegation (vote through proxy)
""")
    
    input("Press Enter to continue...")

def exercise_1_token_distribution(w3, contracts):
    """Exercise 1: Token Distribution"""
    if not contracts or not contracts['token']:
        print("❌ MyToken not deployed")
        return
    
    print("\n" + "="*70)
    print("🧪 EXERCISE 1: TOKEN DISTRIBUTION SIMULATOR")
    print("="*70)
    
    print("""
SCENARIO: You are distributing tokens to 5 employees
═════════════════════════════════════════════════════════════════════════

Initial Situation:
─────────────────
- You (Owner): 1,000,000 MCT (100%)
- Employees: 0 MCT each

Distribution Plan:
──────────────────
- CEO:      200,000 MCT (20%)
- CTO:      150,000 MCT (15%)
- Manager1: 100,000 MCT (10%)
- Manager2: 100,000 MCT (10%)
- Dev:      50,000 MCT  (5%)
- Reserve:  400,000 MCT (40% for future)

TOTAL:     1,000,000 MCT (100%)


✅ Quiz: What would happen if:

1. CEO quits and wants to burn his tokens?
   A) He loses the 200k MCT forever
   B) Total supply reduces to 800k MCT
   C) Everyone's percentage increases
   → All correct! Tokens disappear.

2. You want to mint 100k new tokens to Manager3?
   A) You get -100k (reduced)
   B) Total supply becomes 1,100k
   C) Manager3 gets 100k
   → All correct! New tokens created.

3. If Manager1 (100k) transfers 50k to Manager2:
   A) Manager1 has 50k
   B) Manager2 has 150k
   C) Total supply stays 1M
   → All correct! Just redistribution.

💡 Real-world: Companies like Uniswap distributed 1B tokens this way!
""")
    
    input("Press Enter to continue...")

def view_contracts_info(w3, contracts):
    """View deployed contracts"""
    if not contracts:
        print("❌ No contracts found")
        return
    
    print("\n" + "="*70)
    print("📊 DEPLOYED CONTRACTS")
    print("="*70)
    
    if contracts['token']:
        token = contracts['token']
        print(f"\n✅ MyToken (ERC-20)")
        print(f"   Address:   {token['address']}")
        print(f"   TX Hash:   {token['tx_hash']}")
        print(f"   Block:     {token['block']}")
    else:
        print(f"\n❌ MyToken: Not deployed")
    
    if contracts['dao']:
        dao = contracts['dao']
        print(f"\n✅ SimpleDAO")
        print(f"   Address:   {dao['address']}")
        print(f"   TX Hash:   {dao['tx_hash']}")
        print(f"   Block:     {dao['block']}")
    else:
        print(f"\n❌ SimpleDAO: Not deployed")

def account_status(w3):
    """Show account status"""
    print("\n" + "="*70)
    print("👤 ACCOUNT STATUS")
    print("="*70)
    
    accounts = w3.eth.accounts
    for i, acc in enumerate(accounts):
        balance = w3.eth.get_balance(acc)
        balance_eth = w3.from_wei(balance, 'ether')
        nonce = w3.eth.get_transaction_count(acc)
        print(f"\nAccount {i}:")
        print(f"  Address: {acc}")
        print(f"  Balance: {balance_eth:.4f} ETH")
        print(f"  Nonce:   {nonce}")

def main():
    """Main program"""
    print("\n🚀 Welcome to Blockchain Training Program!")
    
    # Connect
    print("\n🔗 Connecting to blockchain...")
    w3 = connect_blockchain()
    if not w3:
        return
    print(f"✓ Connected! (Block #{w3.eth.block_number})")
    
    # Load contracts
    print("📦 Loading contracts...")
    contracts = load_contracts()
    if contracts:
        if contracts['token']:
            print("✓ MyToken loaded")
        if contracts['dao']:
            print("✓ SimpleDAO loaded")
    
    # Main loop
    while True:
        print_menu()
        choice = input("Select lesson/exercise (1-10, or 'q' to quit): ").strip()
        
        if choice == 'q':
            print("\n👋 Goodbye! Keep learning!")
            break
        
        if choice == '1':
            lesson_1_erc20(w3)
        elif choice == '2':
            lesson_2_token_transactions(w3, contracts)
        elif choice == '3':
            lesson_3_dao(w3)
        elif choice == '6':
            exercise_1_token_distribution(w3, contracts)
        elif choice == '9':
            view_contracts_info(w3, contracts)
        elif choice == '10':
            account_status(w3)
        else:
            print("⏳ Coming soon!")

if __name__ == '__main__':
    main()
