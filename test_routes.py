import sys
import os
os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')
sys.path.insert(0, os.getcwd())

from server import app

print("Flask app routes:")
print("=" * 80)
for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint:40s} {rule.methods:20s} {rule.rule}")
