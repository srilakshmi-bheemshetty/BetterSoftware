#!/usr/bin/env python3
"""Test MongoDB Atlas connection directly"""

import sys
sys.path.insert(0, 'src/apps/backend')

from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load configuration
load_dotenv()

# Test connection string
connection_string = 'mongodb+srv://Sri:Sri12345%40@cluster0.mypfzii.mongodb.net/frm-boilerplate-dev?appName=Cluster0'

print(f"Testing MongoDB Atlas connection...")
print(f"Connection string (masked): mongodb+srv://Sri:***@cluster0.mypfzii.mongodb.net/frm-boilerplate-dev")

try:
    client = MongoClient(connection_string, serverSelectionTimeoutMS=5000)
    # Attempt to connect
    client.admin.command('ismaster')
    print("✅ SUCCESS: Connected to MongoDB Atlas!")
    
    # List databases
    databases = client.list_database_names()
    print(f"Available databases: {databases}")
    
    # Check our database
    db = client['frm-boilerplate-dev']
    collections = db.list_collection_names()
    print(f"Collections in frm-boilerplate-dev: {collections}")
    
except Exception as e:
    print(f"❌ FAILED: {type(e).__name__}")
    print(f"Error: {str(e)}")
    import traceback
    traceback.print_exc()
