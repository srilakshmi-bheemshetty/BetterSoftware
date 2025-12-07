#!/usr/bin/env python
import sys
import os

# Make sure we can import from the backend directory
sys.path.insert(0, os.path.dirname(__file__))

from server import app

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
