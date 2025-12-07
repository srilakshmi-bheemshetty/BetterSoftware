# Task Comments API - Visual Architecture & Flow

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT APPLICATION                       │
│                      (React Frontend)                           │
└────────────────────────────────┬────────────────────────────────┘
                                 │
                      Authorization Header
                      (JWT Token)
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FLASK BACKEND SERVER                       │
│                     (server.py)                                │
└────────┬──────────────────────────────────────────────┬─────────┘
         │                                              │
         │                    ┌──────────────────────────┘
         │                    │
         ▼                    ▼
┌──────────────────┐  ┌─────────────────────┐
│ TaskRestApiServer│  │CommentRestApiServer │  ← NEW MODULE
└──────────────────┘  └──────────┬──────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │ CommentRouter          │
                    │ (URL Registration)     │
                    └────────────┬───────────┘
                                 │
                                 ▼
                    ┌────────────────────────┐
                    │ CommentView (MethodView)
                    │ - POST (Create)        │
                    │ - GET (Read)           │
                    │ - PATCH (Update)       │
                    │ - DELETE (Delete)      │
                    └────────────┬───────────┘
                                 │
                    ┌────────────▼───────────┐
                    │ CommentService         │
                    │ (Business Logic)       │
                    └────┬──────────┬────────┘
                         │          │
        ┌────────────────┘          └────────────────┐
        │                                            │
        ▼                                            ▼
┌──────────────────┐                        ┌──────────────────┐
│ CommentReader    │                        │ CommentWriter    │
│ - get_comment()  │                        │ - create_comment │
│ - get_paginated_ │                        │ - update_comment │
│   comments()     │                        │ - delete_comment │
└────────┬─────────┘                        └────────┬─────────┘
         │                                          │
         └──────────────────┬─────────────────────┘
                            │
                            ▼
                ┌──────────────────────────┐
                │ CommentRepository        │
                │ - collection()           │
                │ - MongoDB operations     │
                │ - Indexes & Validation   │
                └────────────┬─────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │    MongoDB      │
                    │  "comments"     │
                    │  Collection     │
                    └─────────────────┘
```

---

## Request-Response Flow

### Create Comment Flow
```
1. Client sends POST request with comment data and JWT token
   ↓
2. CommentView.post() receives request
   - Validates content field
   - Checks authorization header
   ↓
3. CommentService.create_comment() is called
   ↓
4. CommentWriter.create_comment() executes
   - Creates CommentModel object
   - Converts to BSON
   ↓
5. CommentRepository.collection() inserts to MongoDB
   - Creates with active=True, created_at=now
   ↓
6. CommentUtil converts BSON back to Comment domain object
   ↓
7. Response sent back (201 Created) with Comment JSON
```

### Get Comments Flow
```
1. Client sends GET request with optional pagination params and JWT token
   ↓
2. CommentView.get() receives request
   - Extracts page, size from query params
   - Validates pagination parameters (> 0)
   ↓
3. CommentService.get_paginated_comments() is called
   ↓
4. CommentReader.get_paginated_comments() executes
   - Query: {task_id: X, active: True}
   - Count total documents
   - Calculate pagination (skip, limit)
   - Sort by created_at DESC
   ↓
5. CommentRepository executes MongoDB query
   - Skip to page offset
   - Limit to page size
   - Returns cursor
   ↓
6. Convert each BSON document to Comment object
   ↓
7. Response sent back (200 OK) with paginated results
```

### Update Comment Flow
```
1. Client sends PATCH request with new content and JWT token
   ↓
2. CommentView.patch() receives request
   - Validates content field not empty
   ↓
3. CommentService.update_comment() is called
   ↓
4. CommentWriter.update_comment() executes
   - Queries MongoDB with {_id: X, task_id: Y, active: True}
   - Updates {content: new_content, updated_at: now}
   - Returns updated document (ReturnDocument.AFTER)
   ↓
5. If not found, raises CommentNotFoundError (404)
   ↓
6. Convert updated BSON to Comment object
   ↓
7. Response sent back (200 OK) with updated Comment
```

### Delete Comment Flow
```
1. Client sends DELETE request with JWT token
   ↓
2. CommentView.delete() receives request
   ↓
3. CommentService.delete_comment() is called
   ↓
4. CommentWriter.delete_comment() executes
   - First retrieves comment (checks existence)
   - If not found, raises CommentNotFoundError (404)
   ↓
5. Soft delete: Update {active: False, updated_at: now}
   - Does NOT remove document
   - Preserves history
   ↓
6. Return CommentDeletionResult
   ↓
7. Response sent back (204 No Content)
```

---

## Database Query Patterns

### List Comments by Task (Paginated)
```
Query:
  db.comments.find({task_id: "xyz", active: true})
              .sort({created_at: -1})
              .skip((page-1)*size)
              .limit(size)

Index Used:
  (task_id, created_at)
```

### Get Single Comment
```
Query:
  db.comments.findOne({_id: ObjectId("..."), task_id: "xyz", active: true})

Index Used:
  Default _id index + task_id filter
```

### Update Comment
```
Query:
  db.comments.findOneAndUpdate(
    {_id: ObjectId("..."), task_id: "xyz", active: true},
    {$set: {content: "...", updated_at: new Date()}},
    {returnDocument: "after"}
  )
```

### Delete Comment (Soft)
```
Query:
  db.comments.findOneAndUpdate(
    {_id: ObjectId("...")},
    {$set: {active: false, updated_at: new Date()}},
    {returnDocument: "after"}
  )
```

---

## Data Flow Diagram

```
Incoming Request
      │
      ├─ Validation Layer
      │  └─ Check Authorization
      │  └─ Check Required Fields
      │
      ├─ Service Layer
      │  └─ CommentService
      │     ├─ Coordinates operations
      │     └─ Handles business logic
      │
      ├─ Business Logic Layer
      │  ├─ CommentReader (Queries)
      │  │  └─ Get operations
      │  │
      │  └─ CommentWriter (Commands)
      │     ├─ Create operations
      │     ├─ Update operations
      │     └─ Delete operations
      │
      ├─ Data Access Layer
      │  └─ CommentRepository
      │     ├─ Abstracts MongoDB
      │     └─ Manages indexes
      │
      └─ Persistence
         └─ MongoDB
            ├─ CRUD operations
            ├─ Schema validation
            └─ Index usage
```

---

## Module Dependencies

```
comment/
│
├── types.py
│   └─ Defines: Comment, CreateCommentParams, etc.
│      Depends on: nothing (pure data)
│
├── errors.py
│   └─ Defines: CommentNotFoundError, etc.
│      Depends on: AppError (from modules.application)
│
├── comment_service.py
│   └─ Facade for all operations
│      Depends on: CommentReader, CommentWriter, types
│
├── internal/comment_reader.py
│   └─ Query operations
│      Depends on: CommentRepository, types, CommentUtil
│
├── internal/comment_writer.py
│   └─ Create/Update/Delete operations
│      Depends on: CommentRepository, types, CommentUtil, CommentReader
│
├── internal/comment_util.py
│   └─ Utility functions
│      Depends on: CommentModel, types
│
├── internal/store/comment_model.py
│   └─ MongoDB model
│      Depends on: BaseModel (from modules.application)
│
├── internal/store/comment_repository.py
│   └─ Data access
│      Depends on: CommentModel, ApplicationRepository
│
├── rest_api/comment_view.py
│   └─ HTTP handlers
│      Depends on: CommentService, types, errors, auth middleware
│
├── rest_api/comment_router.py
│   └─ Route registration
│      Depends on: CommentView, Flask
│
└── rest_api/comment_rest_api_server.py
   └─ Blueprint setup
      Depends on: CommentRouter, Flask
```

---

## Test Architecture

```
Tests/
│
├── base_test_comment.py
│  ├─ BaseTestComment (unittest.TestCase)
│  ├─ Setup/Teardown
│  ├─ URL helpers
│  ├─ Account/Token helpers
│  ├─ Task/Comment creation helpers
│  ├─ HTTP request helpers
│  └─ Assertion helpers
│
├── test_comment_api.py
│  └─ TestCommentApi(BaseTestComment)
│     ├─ Create tests (5)
│     ├─ Get tests (10)
│     ├─ Update tests (6)
│     ├─ Delete tests (4)
│     └─ Multi-op tests (3)
│
└── test_comment_service.py
   └─ TestCommentService(BaseTestComment)
      ├─ Create service tests (2)
      ├─ Get service tests (3)
      ├─ Update service tests (2)
      └─ Delete service tests (3)
```

---

## Authentication & Authorization Flow

```
1. Client has JWT Token
   │
   ▼
2. Request includes "Authorization: Bearer <token>"
   │
   ▼
3. access_auth_middleware validates token
   ├─ Checks header exists
   ├─ Validates signature
   ├─ Checks expiration
   │
   ▼ (If valid)
4. Token decoded to get account_id
   │
   ▼
5. Request processed with account_id context
   │
   ▼ (If invalid)
6. Return 401 Unauthorized
```

---

## Error Handling Flow

```
User Request
    │
    ▼
Try: Process request
    │
    ├─ Success ─────────────────┐
    │                           │
    │ Error Occurs              │
    │    │                      │
    │    └─ Custom Exception    │
    │        (AppError subclass)│
    │        │                  │
    │        ├─ CommentNotFoundError
    │        │  └─ 404 status
    │        │
    │        ├─ CommentBadRequestError
    │        │  └─ 400 status
    │        │
    │        └─ Other errors
    │           └─ Handled by middleware
    │
    ▼                          ▼
Return Error Response    Return Success Response
(JSON with code/message) (JSON with data)
```

---

## Performance Optimization

```
Indexes on 'comments' collection:

1. Composite: (task_id, created_at)
   └─ Used for: List comments on task with sorting
   
2. Composite: (task_id, account_id)
   └─ Used for: Account-specific filtering
   
3. Single: (created_at)
   └─ Used for: Sorting and time-range queries
   
4. Single: (updated_at)
   └─ Used for: Tracking modifications

Queries utilize indexes for:
✓ Quick lookups
✓ Efficient sorting
✓ Reduced memory usage
✓ Better response times
```

---

## Pagination Logic

```
Input: page=2, size=10

Process:
  skip = (page - 1) * size + offset
       = (2 - 1) * 10 + 0
       = 10

  limit = size
        = 10

Query:
  db.comments.find(...).skip(10).limit(10)
  
Returns:
  Items 11-20 from all results

Response includes:
  - items: [comment 11, comment 12, ..., comment 20]
  - total_count: (total number of comments)
  - total_pages: (total_count + size - 1) / size
  - pagination_params: {page: 2, size: 10, offset: 0}
```

---

## State Transitions

```
Comment Lifecycle:

CREATE
  │
  ├─ active: true
  ├─ created_at: now
  ├─ updated_at: null
  │
  ▼
ACTIVE STATE
  │
  ├─ Can be READ
  ├─ Can be UPDATED
  ├─ Can be DELETED
  │
  ├─ On UPDATE:
  │  └─ updated_at: now
  │
  ▼
DELETE (Soft)
  │
  ├─ active: false
  ├─ updated_at: now
  │
  ▼
INACTIVE STATE
  │
  ├─ Not returned in queries
  ├─ Not updatable
  ├─ Cannot delete again
  │
  Note: Document still exists in DB
        (Preserved for audit trail)
```

---

**Complete Visual Architecture for Task Comments API**
