#!/usr/bin/env python3
"""
Blockchain Frontend Server - Displays Accounts and Balances
Connects to local Ethereum PoA blockchain via JSON-RPC
"""

import os
import sys
import json
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from web3 import Web3
from decimal import Decimal

# Configuration
VALIDATOR1_URL = "http://127.0.0.1:8545"
VALIDATOR2_URL = "http://127.0.0.1:8547"
FRONTEND_PORT = 5000

# Initialize Flask
app = Flask(__name__, template_folder='.', static_folder='.')

# Enable CORS for all routes
CORS(app, origins=["*"], supports_credentials=True)

# Connect to blockchain
w3 = Web3(Web3.HTTPProvider(VALIDATOR1_URL))

# ═══════════════════════════════════════════════════════════════════════════
# ROUTES
# ═══════════════════════════════════════════════════════════════════════════

@app.route('/')
def index():
    """Serve the main frontend HTML page"""
    return render_template('blockchain_dashboard.html')


@app.route('/api/status')
def api_status():
    """Get blockchain connection status"""
    try:
        is_connected = w3.is_connected()
        if is_connected:
            block_number = w3.eth.block_number
            chain_id = w3.eth.chain_id
            return jsonify({
                'status': 'connected',
                'block_number': block_number,
                'chain_id': chain_id,
                'network': 'Private PoA Blockchain'
            })
        else:
            return jsonify({
                'status': 'disconnected',
                'error': 'Cannot connect to blockchain'
            }), 503
    except Exception as e:
        return jsonify({
            'status': 'error',
            'error': str(e)
        }), 500


@app.route('/api/accounts')
def api_accounts():
    """Get all accounts on the blockchain"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        accounts = w3.eth.accounts
        
        # Get balances for each account
        accounts_data = []
        for account in accounts:
            balance_wei = w3.eth.get_balance(account)
            balance_eth = float(Web3.from_wei(balance_wei, 'ether'))
            
            accounts_data.append({
                'address': account,
                'balance_eth': balance_eth,
                'balance_wei': str(balance_wei),
                'display_balance': f"{balance_eth:.4f} ETH"
            })
        
        return jsonify({
            'success': True,
            'count': len(accounts_data),
            'accounts': accounts_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/account/<address>')
def api_account_detail(address):
    """Get detailed info about a specific account"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        # Validate address
        if not Web3.is_address(address):
            return jsonify({'error': 'Invalid address'}), 400
        
        # Checksum address
        address = Web3.to_checksum_address(address)
        
        # Get balance
        balance_wei = w3.eth.get_balance(address)
        balance_eth = float(Web3.from_wei(balance_wei, 'ether'))
        
        # Get transaction count (nonce)
        tx_count = w3.eth.get_transaction_count(address)
        
        return jsonify({
            'success': True,
            'address': address,
            'balance_eth': balance_eth,
            'balance_wei': str(balance_wei),
            'transaction_count': tx_count,
            'display_balance': f"{balance_eth:.4f} ETH"
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/send-transaction', methods=['POST'])
def api_send_transaction():
    """Send a transaction between accounts"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        data = request.json
        
        # Validate input
        if not data.get('from') or not data.get('to') or not data.get('amount'):
            return jsonify({'error': 'Missing required fields: from, to, amount'}), 400
        
        from_address = Web3.to_checksum_address(data['from'])
        to_address = Web3.to_checksum_address(data['to'])
        amount_eth = float(data['amount'])
        password = data.get('password', '')
        
        # Convert amount to Wei
        amount_wei = Web3.to_wei(amount_eth, 'ether')
        
        # Unlock account
        try:
            w3.geth.personal.unlock_account(from_address, password, 300)
        except Exception as e:
            return jsonify({
                'success': False,
                'error': f'Failed to unlock account: {str(e)}'
            }), 401
        
        # Build transaction
        tx = {
            'from': from_address,
            'to': to_address,
            'value': amount_wei,
            'gas': 21000,
            'gasPrice': w3.eth.gas_price,
            'nonce': w3.eth.get_transaction_count(from_address)
        }
        
        # Send transaction
        tx_hash = w3.eth.send_transaction(tx)
        
        return jsonify({
            'success': True,
            'transaction_hash': tx_hash.hex(),
            'from': from_address,
            'to': to_address,
            'amount': amount_eth,
            'message': 'Transaction sent! Wait 5-10 seconds for confirmation.'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/transaction/<tx_hash>')
def api_transaction_receipt(tx_hash):
    """Get transaction receipt"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        receipt = w3.eth.get_transaction_receipt(tx_hash)
        
        if receipt is None:
            return jsonify({
                'success': False,
                'status': 'pending',
                'message': 'Transaction is still pending (not yet in a block)'
            })
        
        return jsonify({
            'success': True,
            'status': 'confirmed',
            'transaction_hash': tx_hash,
            'block_number': receipt['blockNumber'],
            'status': 'Success' if receipt['status'] == 1 else 'Failed',
            'gas_used': receipt['gasUsed'],
            'from': receipt['from'],
            'to': receipt['to'],
            'value': str(receipt['value']),
            'value_eth': float(Web3.from_wei(receipt['value'], 'ether'))
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/block/<int:block_number>')
def api_block_detail(block_number):
    """Get block information"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        block = w3.eth.get_block(block_number)
        
        return jsonify({
            'success': True,
            'block_number': block['number'],
            'hash': block['hash'].hex(),
            'timestamp': block['timestamp'],
            'miner': block['miner'],
            'transactions': len(block['transactions']),
            'gas_used': block['gasUsed'],
            'gas_limit': block['gasLimit']
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/peers')
def api_peers():
    """Get connected peers"""
    try:
        if not w3.is_connected():
            return jsonify({'error': 'Blockchain not connected'}), 503
        
        try:
            peers = w3.geth.admin.peers()
            return jsonify({
                'success': True,
                'peer_count': len(peers),
                'peers': [
                    {
                        'id': p.get('id', 'N/A'),
                        'name': p.get('name', 'N/A'),
                        'caps': p.get('caps', [])
                    }
                    for p in peers
                ]
            })
        except:
            # Fallback: use admin_peerCount
            return jsonify({
                'success': True,
                'peer_count': w3.net.peer_count,
                'peers': []
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


# ═══════════════════════════════════════════════════════════════════════════
# ERROR HANDLERS
# ═══════════════════════════════════════════════════════════════════════════

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    # Check if web3 is connected
    if not w3.is_connected():
        print("❌ ERROR: Cannot connect to blockchain at", VALIDATOR1_URL)
        print("Make sure the validators are running!")
        print("\nTo start validators, run in another terminal:")
        print("  cd /path/to/private-blockchain")
        print("  ./start-all.sh")
        sys.exit(1)
    
    print("\n" + "="*70)
    print("🌐 BLOCKCHAIN FRONTEND SERVER")
    print("="*70)
    print(f"✓ Connected to: {VALIDATOR1_URL}")
    print(f"✓ Block Number: {w3.eth.block_number}")
    print(f"✓ Chain ID: {w3.eth.chain_id}")
    print(f"\n🚀 Frontend running on: http://127.0.0.1:{FRONTEND_PORT}")
    print("\n💡 Open this in your browser:")
    print(f"   http://127.0.0.1:{FRONTEND_PORT}")
    print("\n⚠️  Press Ctrl+C to stop the server")
    print("="*70 + "\n")
    
    # Run the app
    app.run(host='127.0.0.1', port=FRONTEND_PORT, debug=True, use_reloader=False)
