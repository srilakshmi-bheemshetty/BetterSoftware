#!/usr/bin/env python3
"""Minimal Flask test to debug the 500 error"""

import sys
import os
sys.path.insert(0, r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')
os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty')

from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/test-account', methods=['POST'])
def test_account():
    """Test the account creation logic"""
    try:
        data = request.get_json()
        print(f"Received data: {data}", flush=True)
        
        from modules.account.account_service import AccountService
        from modules.account.types import CreateAccountByUsernameAndPasswordParams
        
        params = CreateAccountByUsernameAndPasswordParams(**data)
        print(f"Created params: {params}", flush=True)
        
        account = AccountService.create_account_by_username_and_password(params=params)
        print(f"Account created: {account.id}", flush=True)
        
        return jsonify({
            'id': account.id,
            'username': account.username,
            'first_name': account.first_name,
            'last_name': account.last_name
        }), 201
        
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {str(e)}", flush=True)
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting test server...", flush=True)
    app.run(host='127.0.0.1', port=8081, debug=False, use_reloader=False)
