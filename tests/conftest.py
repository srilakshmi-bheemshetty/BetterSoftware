import sys
from pathlib import Path

# Add src/apps/backend to the Python path so imports work correctly
backend_path = Path(__file__).parent.parent / "src" / "apps" / "backend"
if str(backend_path) not in sys.path:
    sys.path.insert(0, str(backend_path))
