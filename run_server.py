import sys
sys.path.insert(0, r'e:\Personal\Projects\BetterSW\flask-react-assessment-srilakshmi-bheemshetty\src\apps\backend')

from server import app

if __name__ == '__main__':
    print("Starting Flask server on http://127.0.0.1:8080")
    app.run(host='127.0.0.1', port=8080, debug=False, use_reloader=False)
