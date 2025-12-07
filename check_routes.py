import sys
import os

os.chdir(r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')
sys.path.insert(0, os.getcwd())

# Create Flask app first
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})

# Now register blueprints without the Temporal stuff
from bin.blueprints import api_blueprint, img_assets_blueprint, react_blueprint
from modules.authentication.rest_api.authentication_rest_api_server import AuthenticationRestApiServer
from modules.account.rest_api.account_rest_api_server import AccountRestApiServer
from modules.task.rest_api.task_rest_api_server import TaskRestApiServer
from modules.comment.rest_api.comment_rest_api_server import CommentRestApiServer

# Register blueprints
authentication_blueprint = AuthenticationRestApiServer.create()
api_blueprint.register_blueprint(authentication_blueprint)

account_blueprint = AccountRestApiServer.create()
api_blueprint.register_blueprint(account_blueprint)

task_blueprint = TaskRestApiServer.create()
api_blueprint.register_blueprint(task_blueprint)

comment_blueprint = CommentRestApiServer.create()
api_blueprint.register_blueprint(comment_blueprint)

app.register_blueprint(api_blueprint)
app.register_blueprint(img_assets_blueprint)
app.register_blueprint(react_blueprint)

print("Flask app routes:")
print("=" * 100)
for rule in sorted(app.url_map.iter_rules(), key=lambda x: x.rule):
    print(f"{rule.rule:60s} {str(rule.methods):30s} {rule.endpoint}")
