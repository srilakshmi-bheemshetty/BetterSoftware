import requests
import json

BASE_URL = "http://127.0.0.1:8080"

# Test 1: Create a test account first
print("=" * 80)
print("TEST 1: Create an account")
print("=" * 80)
account_response = requests.post(
    f"{BASE_URL}/api/accounts",
    json={
        "first_name": "Test",
        "last_name": "User",
        "email": "test@example.com"
    }
)
print(f"Status: {account_response.status_code}")
print(f"Response: {json.dumps(account_response.json(), indent=2)}")

if account_response.status_code in [200, 201]:
    account_id = account_response.json().get("id") or account_response.json().get("data", {}).get("id")
    print(f"Account ID: {account_id}")
    
    # Test 2: Create a task
    print("\n" + "=" * 80)
    print("TEST 2: Create a task")
    print("=" * 80)
    task_response = requests.post(
        f"{BASE_URL}/api/accounts/{account_id}/tasks",
        json={
            "name": "Test Task",
            "description": "This is a test task"
        }
    )
    print(f"Status: {task_response.status_code}")
    print(f"Response: {json.dumps(task_response.json(), indent=2)}")
    
    if task_response.status_code in [200, 201]:
        task_id = task_response.json().get("id") or task_response.json().get("data", {}).get("id")
        print(f"Task ID: {task_id}")
        
        # Test 3: Create a comment
        print("\n" + "=" * 80)
        print("TEST 3: Create a comment")
        print("=" * 80)
        comment_response = requests.post(
            f"{BASE_URL}/api/accounts/{account_id}/tasks/{task_id}/comments",
            json={
                "content": "This is a test comment"
            }
        )
        print(f"Status: {comment_response.status_code}")
        print(f"Response: {json.dumps(comment_response.json(), indent=2)}")
        
        # Test 4: Get comments
        print("\n" + "=" * 80)
        print("TEST 4: Get comments")
        print("=" * 80)
        get_response = requests.get(
            f"{BASE_URL}/api/accounts/{account_id}/tasks/{task_id}/comments"
        )
        print(f"Status: {get_response.status_code}")
        print(f"Response: {json.dumps(get_response.json(), indent=2)}")
