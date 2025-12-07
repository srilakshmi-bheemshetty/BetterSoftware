# Task Comments API Documentation

## Overview

This document describes the REST API for managing comments on tasks. The Comments API allows users to create, read, update, and delete comments associated with specific tasks, implementing full CRUD (Create, Read, Update, Delete) principles.

## API Endpoints

### 1. Create a Comment
**Endpoint:** `POST /api/accounts/{account_id}/tasks/{task_id}/comments`

**Description:** Create a new comment on a task.

**Request Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "This is a comment",
  "created_by": "user@example.com" // Optional, defaults to account_id
}
```

**Response (201 Created):**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "task_id": "507f1f77bcf86cd799439010",
  "account_id": "507f1f77bcf86cd799439012",
  "content": "This is a comment",
  "created_by": "user@example.com",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": null
}
```

**Error Responses:**
- `400 Bad Request` - Missing or invalid content
- `401 Unauthorized` - Missing or invalid token
- `404 Not Found` - Task not found

---

### 2. Get All Comments on a Task
**Endpoint:** `GET /api/accounts/{account_id}/tasks/{task_id}/comments`

**Description:** Retrieve paginated list of comments for a specific task.

**Request Headers:**
```
Authorization: Bearer <access_token>
```

**Query Parameters:**
- `page` (optional, default=1): Page number (must be > 0)
- `size` (optional, default=10): Number of items per page (must be > 0)

**Example:** `GET /api/accounts/{account_id}/tasks/{task_id}/comments?page=1&size=10`

**Response (200 OK):**
```json
{
  "items": [
    {
      "id": "507f1f77bcf86cd799439011",
      "task_id": "507f1f77bcf86cd799439010",
      "account_id": "507f1f77bcf86cd799439012",
      "content": "First comment",
      "created_by": "user@example.com",
      "created_at": "2024-01-15T10:30:00",
      "updated_at": null
    },
    {
      "id": "507f1f77bcf86cd799439013",
      "task_id": "507f1f77bcf86cd799439010",
      "account_id": "507f1f77bcf86cd799439012",
      "content": "Second comment",
      "created_by": "user@example.com",
      "created_at": "2024-01-15T10:35:00",
      "updated_at": null
    }
  ],
  "pagination_params": {
    "page": 1,
    "size": 10,
    "offset": 0
  },
  "total_count": 2,
  "total_pages": 1
}
```

**Error Responses:**
- `400 Bad Request` - Invalid pagination parameters
- `401 Unauthorized` - Missing or invalid token

---

### 3. Get a Specific Comment
**Endpoint:** `GET /api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}`

**Description:** Retrieve details of a specific comment.

**Request Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "task_id": "507f1f77bcf86cd799439010",
  "account_id": "507f1f77bcf86cd799439012",
  "content": "This is a comment",
  "created_by": "user@example.com",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": null
}
```

**Error Responses:**
- `401 Unauthorized` - Missing or invalid token
- `404 Not Found` - Comment not found

---

### 4. Update a Comment
**Endpoint:** `PATCH /api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}`

**Description:** Update the content of an existing comment.

**Request Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "Updated comment content"
}
```

**Response (200 OK):**
```json
{
  "id": "507f1f77bcf86cd799439011",
  "task_id": "507f1f77bcf86cd799439010",
  "account_id": "507f1f77bcf86cd799439012",
  "content": "Updated comment content",
  "created_by": "user@example.com",
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:35:00"
}
```

**Error Responses:**
- `400 Bad Request` - Missing or invalid content
- `401 Unauthorized` - Missing or invalid token
- `404 Not Found` - Comment not found

---

### 5. Delete a Comment
**Endpoint:** `DELETE /api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id}`

**Description:** Delete a comment (soft delete - marks as inactive).

**Request Headers:**
```
Authorization: Bearer <access_token>
```

**Response (204 No Content):**
Empty response body on success.

**Error Responses:**
- `401 Unauthorized` - Missing or invalid token
- `404 Not Found` - Comment not found

---

## Error Codes

The API uses specific error codes for different scenarios:

| Code | HTTP Status | Description |
|------|-------------|-------------|
| `COMMENT_ERR_01` | 404 | Comment not found |
| `COMMENT_ERR_02` | 400 | Bad request (validation error) |
| `ACCESS_TOKEN_INVALID` | 401 | Invalid or expired access token |
| `AUTHORIZATION_HEADER_NOT_FOUND` | 401 | Missing authorization header |

## Data Model

### Comment Object

```python
@dataclass(frozen=True)
class Comment:
    id: str                          # Unique comment ID (MongoDB ObjectId)
    task_id: str                     # Associated task ID
    account_id: str                  # Account ID that owns the task
    content: str                     # Comment text content
    created_by: str                  # User who created the comment
    created_at: datetime             # Timestamp when comment was created
    updated_at: Optional[datetime]   # Timestamp when comment was last updated
```

## Key Features

### 1. Pagination
All list endpoints support pagination with configurable page size:
- Default page size: 10 items
- Supports custom page and size parameters
- Returns total count and total pages

### 2. Soft Deletes
Comments are soft-deleted (marked as inactive) rather than permanently removed. This:
- Preserves audit trail
- Allows recovery if needed
- Prevents orphaned references

### 3. Timestamps
- **created_at**: Automatically set when comment is created, never changes
- **updated_at**: Set to null on creation, updated whenever content changes

### 4. Authentication
All endpoints require a valid access token in the Authorization header:
```
Authorization: Bearer <access_token>
```

## Usage Examples

### Create a Comment
```bash
curl -X POST http://localhost:8080/api/accounts/account123/tasks/task456/comments \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "This task looks good!",
    "created_by": "john@example.com"
  }'
```

### Get All Comments with Pagination
```bash
curl -X GET "http://localhost:8080/api/accounts/account123/tasks/task456/comments?page=1&size=10" \
  -H "Authorization: Bearer <token>"
```

### Update a Comment
```bash
curl -X PATCH http://localhost:8080/api/accounts/account123/tasks/task456/comments/comment789 \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Updated comment text"
  }'
```

### Delete a Comment
```bash
curl -X DELETE http://localhost:8080/api/accounts/account123/tasks/task456/comments/comment789 \
  -H "Authorization: Bearer <token>"
```

## Architecture

The comment module follows the same layered architecture as other modules in the application:

```
comment/
├── types.py                    # Data types and DTOs
├── errors.py                   # Custom exception classes
├── comment_service.py          # Main service class
├── internal/
│   ├── comment_reader.py       # Read operations
│   ├── comment_writer.py       # Write operations
│   ├── comment_util.py         # Utility functions
│   └── store/
│       ├── comment_model.py    # MongoDB model
│       └── comment_repository.py # Database access
└── rest_api/
    ├── comment_view.py         # HTTP request handling
    ├── comment_router.py       # Route definitions
    └── comment_rest_api_server.py # API initialization
```

## Testing

Comprehensive test suites are provided:

### API Tests (`test_comment_api.py`)
- 30+ test cases covering all CRUD operations
- Authentication and authorization tests
- Pagination and validation tests
- Edge cases and error scenarios

### Service Tests (`test_comment_service.py`)
- Business logic validation
- Direct service method testing
- Data consistency checks

### Base Test Class (`base_test_comment.py`)
- Helper methods for common operations
- Account and task creation utilities
- Request/response assertion helpers

To run tests:
```bash
pytest tests/modules/comment/ -v
```

## Validation Rules

1. **Content**: Required field, cannot be empty
2. **Task ID**: Must be a valid task ID
3. **Page/Size**: Must be greater than 0
4. **Authentication**: Valid token required for all endpoints

## Rate Limiting

No explicit rate limiting is currently implemented. Consider implementing rate limiting at the infrastructure level if needed.

## Security Considerations

1. **Authentication**: All endpoints require valid JWT tokens
2. **Authorization**: Users can only access comments within their account context
3. **Soft Deletes**: Deleted comments remain in database (audit trail)
4. **Input Validation**: All inputs are validated server-side
