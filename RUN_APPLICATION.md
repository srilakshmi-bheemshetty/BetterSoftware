# Running the Application

## ⚠️ Prerequisites

The application requires:
1. **MongoDB** - Running on `localhost:27017`
2. **Temporal Server** - Running on `localhost:7233` (optional for testing APIs)

## Option 1: Run with Docker Compose (Recommended)

```bash
# Start all services (MongoDB, Temporal, and the app)
docker-compose -f docker-compose.dev.yml up

# App will be available at: http://localhost:8080
# Frontend at: http://localhost:3000
```

## Option 2: Run MongoDB Locally & Skip Temporal

### Start MongoDB

**On Windows:**
```bash
# If MongoDB is installed
mongod

# Or with Docker
docker run -d -p 27017:27017 --name mongodb mongo:5.0
```

**Check MongoDB is running:**
```bash
# MongoDB should be at localhost:27017
python -c "from pymongo import MongoClient; print(MongoClient('mongodb://localhost:27017'))"
```

### Start the Flask Server

```bash
cd src/apps/backend
python server.py

# Server will be at: http://localhost:8080
# (Temporal error is non-critical for API testing)
```

## Option 3: Test APIs Without Running Full Server

Use the verification script and run unit tests:

```bash
# Verify implementation
python verify_comment_api.py

# Run tests (requires pytest)
pip install pytest
pytest tests/modules/comment/ -v
```

## Testing the Comment API

Once the server is running, test the endpoints:

```bash
# Create a comment
curl -X POST http://localhost:8080/api/accounts/{account_id}/tasks/{task_id}/comments \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"content": "Test comment"}'

# List comments
curl -X GET http://localhost:8080/api/accounts/{account_id}/tasks/{task_id}/comments \
  -H "Authorization: Bearer <access_token>"

# Get single comment
curl -X GET http://localhost:8080/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id} \
  -H "Authorization: Bearer <access_token>"

# Update comment
curl -X PATCH http://localhost:8080/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id} \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"content": "Updated comment"}'

# Delete comment
curl -X DELETE http://localhost:8080/api/accounts/{account_id}/tasks/{task_id}/comments/{comment_id} \
  -H "Authorization: Bearer <access_token>"
```

## Environment Variables

See `config/development.yml` for development settings:
- MongoDB URI: `mongodb://localhost:27017/frm-boilerplate-dev`
- Temporal Server: `localhost:7233` (optional)

## Next Steps

1. **Start MongoDB**: `docker run -d -p 27017:27017 --name mongodb mongo:5.0`
2. **Start server**: `python src/apps/backend/server.py`
3. **Test endpoints**: See curl examples above or use Postman
4. **Run tests**: `pytest tests/modules/comment/ -v`
