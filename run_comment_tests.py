#!/usr/bin/env python
"""
Comment API Test Execution Report
This script attempts to run the comment API tests and generates a detailed report.
"""

import subprocess
import sys
import os
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "src" / "apps" / "backend"
sys.path.insert(0, str(backend_path))

print("\n" + "="*80)
print("COMMENT API TEST EXECUTION REPORT")
print("="*80 + "\n")

# Test 1: Check MongoDB connectivity
print("📋 STEP 1: Checking MongoDB connectivity...")
print("-" * 80)

try:
    from pymongo import MongoClient
    client = MongoClient("mongodb://localhost:27017/frm-boilerplate-test", serverSelectionTimeoutMS=2000)
    # Force a connection attempt
    client.admin.command('ping')
    print("✅ MongoDB is running and accessible on localhost:27017")
    mongodb_available = True
except Exception as e:
    print(f"❌ MongoDB is NOT available: {str(e)[:100]}")
    mongodb_available = False

print()

# Test 2: Check test dependencies
print("📋 STEP 2: Checking test dependencies...")
print("-" * 80)

dependencies = ['pytest', 'flask', 'pymongo', 'pydantic']
all_deps_available = True

for dep in dependencies:
    try:
        __import__(dep)
        print(f"✅ {dep:20s} - installed")
    except ImportError:
        print(f"❌ {dep:20s} - NOT installed")
        all_deps_available = False

print()

# Test 3: List available tests
print("📋 STEP 3: Discovering comment API tests...")
print("-" * 80)

test_file = Path(__file__).parent / "tests" / "modules" / "comment" / "test_comment_api.py"
if test_file.exists():
    print(f"✅ Test file found: {test_file}")
    
    # Read and count test methods
    content = test_file.read_text()
    test_count = content.count("def test_")
    print(f"✅ {test_count} test methods discovered")
    
    # List test names
    print("\n   Test Methods:")
    for line in content.split('\n'):
        if 'def test_' in line:
            test_name = line.split('def ')[1].split('(')[0]
            print(f"   • {test_name}")
else:
    print(f"❌ Test file not found: {test_file}")

print()

# Test 4: Run pytest if MongoDB is available
print("📋 STEP 4: Attempting to run pytest...")
print("-" * 80)

if not mongodb_available:
    print("\n⚠️  MONGODB NOT AVAILABLE - Cannot run tests")
    print("\nTo run the tests, you need to start MongoDB first:")
    print("\nOption A: Docker (Recommended)")
    print("  $ docker-compose -f docker-compose.dev.yml up app-db temporal -d")
    print("\nOption B: Local MongoDB Installation")
    print("  $ mongod --dbpath C:\\data\\mongodb")
    print("\nOption C: Windows Service")
    print("  $ net start MongoDB")
else:
    print("\n✅ MongoDB is available - Running tests...\n")
    
    # Run pytest
    os.chdir(Path(__file__).parent)
    result = subprocess.run(
        [sys.executable, "-m", "pytest", 
         "tests/modules/comment/test_comment_api.py", 
         "-v", "--tb=short"],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    if result.returncode == 0:
        print("\n✅ ALL TESTS PASSED!")
    else:
        print(f"\n❌ Tests failed with exit code {result.returncode}")

print("\n" + "="*80)
print("END OF REPORT")
print("="*80 + "\n")
