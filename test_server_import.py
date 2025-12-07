#!/usr/bin/env python3
"""Test if we can import and use the main server"""

import sys
import os
sys.path.insert(0, r'src/apps/backend')
os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty')

from server import app
from datetime import datetime

# Check if the app is properly configured
print(f"Flask app name: {app.name}")
print(f"Flask routes registered: {len(app.url_map._rules)}")
print("\nRoutes:")
for rule in app.url_map.iter_rules():
    if 'account' in rule.rule:
        print(f"  {rule.rule} -> {rule.endpoint} [{', '.join(rule.methods - {'HEAD', 'OPTIONS'})}]")

# Test the POST endpoint programmatically
with app.test_client() as client:
    signup_data = {
        "username": f"testuser_{int(datetime.now().timestamp())}",
        "password": "TestPassword123!",
        "first_name": "Test",
        "last_name": "User"
    }
    
    response = client.post('/api/accounts', json=signup_data)
    print(f"\nTest response status: {response.status_code}")
    print(f"Response data: {response.get_json()}")
