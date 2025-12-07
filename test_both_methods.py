#!/usr/bin/env python3
"""Test Flask app with simulated HTTP request like a real client"""

import sys
import os
sys.path.insert(0, r'src/apps/backend')
os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty')

from server import app
from datetime import datetime
from werkzeug.test import EnvironBuilder
from werkzeug.wrappers import Request

# Test with test_client and headers
with app.test_client() as client:
    signup_data = {
        "username": f"testuser_{int(datetime.now().timestamp())}",
        "password": "TestPassword123!",
        "first_name": "Test",
        "last_name": "User"
    }
    
    # Test like a real HTTP client from browser
    response = client.post(
        '/api/accounts',
        json=signup_data,
        headers={
            'Content-Type': 'application/json',
            'Origin': 'http://localhost:3000'
        }
    )
    print(f"Test response status: {response.status_code}")
    print(f"Response: {response.get_json()}")
    
    # Try accessing the running server via requests
    import requests
    http_response = requests.post(
        'http://127.0.0.1:8080/api/accounts',
        json=signup_data,
        headers={'Content-Type': 'application/json'}
    )
    print(f"\nHTTP response status: {http_response.status_code}")
    print(f"HTTP response: {http_response.text[:300]}")
