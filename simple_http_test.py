import http.client
import json

# Create connection
conn = http.client.HTTPConnection("127.0.0.1", 8080)

# Make GET request to /api/accounts
headers = {"Content-Type": "application/json"}
conn.request("GET", "/api/accounts", headers=headers)

# Get response
response = conn.getresponse()
data = response.read()

print(f"Status Code: {response.status}")
print(f"Status: {response.reason}")
print(f"Response Headers: {dict(response.getheaders())}")
print(f"Response Body:\n{data.decode('utf-8')}")

conn.close()
