import sys
from pathlib import Path
from unittest.mock import patch
import mongomock

# Add backend to path
backend_path = Path(__file__).parent.parent / "src" / "apps" / "backend"
if str(backend_path) not in sys.path:
    sys.path.insert(0, str(backend_path))

# Patch pymongo before importing the app
original_mongo_client = None

def mock_mongo_client(*args, **kwargs):
    """Return a mongomock client instead of real MongoDB"""
    return mongomock.MongoClient(*args, **kwargs)

# This will be applied in conftest.py fixture
