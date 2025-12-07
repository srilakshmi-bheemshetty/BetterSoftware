#!/usr/bin/env python3
"""Test account creation directly"""

import sys
sys.path.insert(0, r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')

# Set up environment
import os
os.environ['FLASK_ENV'] = 'development'
os.environ['CONFIG_PATH'] = r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\config'

from modules.account.account_service import AccountService
from modules.account.types import CreateAccountByUsernameAndPasswordParams
from datetime import datetime

try:
    params = CreateAccountByUsernameAndPasswordParams(
        username=f"testuser_{int(datetime.now().timestamp())}",
        password="TestPassword123!",
        first_name="Test",
        last_name="User"
    )
    
    print(f"Creating account with username: {params.username}")
    account = AccountService.create_account_by_username_and_password(params=params)
    print(f"SUCCESS! Created account:")
    print(f"  ID: {account.id}")
    print(f"  Username: {account.username}")
    print(f"  First Name: {account.first_name}")
    print(f"  Last Name: {account.last_name}")
    
except Exception as e:
    print(f"ERROR: {type(e).__name__}")
    print(f"Message: {str(e)}")
    import traceback
    traceback.print_exc()
