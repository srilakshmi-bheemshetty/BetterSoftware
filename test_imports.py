import sys
import os
os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')
sys.path.insert(0, os.getcwd())

try:
    print("Testing module imports...")
    from modules.authentication.rest_api.authentication_rest_api_server import AuthenticationRestApiServer
    print("✓ Authentication API loaded")
    
    from modules.account.rest_api.account_rest_api_server import AccountRestApiServer
    print("✓ Account API loaded")
    
    from modules.task.rest_api.task_rest_api_server import TaskRestApiServer
    print("✓ Task API loaded")
    
    from modules.comment.rest_api.comment_rest_api_server import CommentRestApiServer
    print("✓ Comment API loaded")
    
    print("\nAll modules loaded successfully!")
    
    print("\nTesting Flask app creation...")
    from server import app
    print(f"Flask app: {app}")
    print(f"Blueprint count: {len(app.blueprints)}")
    for name, bp in app.blueprints.items():
        print(f"  - {name}: {bp.url_prefix}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
