import http.client
import json

# Create connection
conn = http.client.HTTPConnection("127.0.0.1", 8080)

# Make POST request to create account (no auth needed)
headers = {"Content-Type": "application/json"}
body = json.dumps({
    "first_name": "Test",
    "last_name": "User",
    "email": "test@example.com"
})

print("Creating account...")
conn.request("POST", "/api/accounts", body, headers)

# Get response
response = conn.getresponse()
data = response.read()

print(f"Status Code: {response.status}")
print(f"Status: {response.reason}")
try:
    response_json = json.loads(data.decode('utf-8'))
    print(f"Response Body:\n{json.dumps(response_json, indent=2)}")
except:
    print(f"Response Body:\n{data.decode('utf-8')}")

conn.close()
