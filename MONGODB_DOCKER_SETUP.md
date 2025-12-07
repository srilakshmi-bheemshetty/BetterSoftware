# Getting MongoDB Running with Docker

## Quick Start for MongoDB Only

Since you're using Docker, here's how to start just MongoDB:

### Step 1: Start Docker Desktop

1. Open **Docker Desktop** application on your Windows machine
2. Wait for it to fully start (check the taskbar icon)
3. Verify it's running:
   ```bash
   docker --version
   ```

### Step 2: Start MongoDB Container

Once Docker is running, execute:

```bash
docker run -d -p 27017:27017 --name mongodb-dev mongo:5.0
```

Or with a volume for persistent data:

```bash
docker run -d -p 27017:27017 --name mongodb-dev -v mongodb_data:/data/db mongo:5.0
```

### Step 3: Verify MongoDB is Running

```bash
docker ps
```

You should see `mongodb-dev` in the list.

### Step 4: Start Flask Server

```bash
cd src/apps/backend
python server.py
```

### Step 5: Test the API

```bash
# Get a list of accounts (initial test)
curl http://localhost:8080/api/accounts
```

─────────────────────────────────────────────────────────────────────────────

## Or Use Docker Compose (Easier)

If you want MongoDB + Temporal + all services:

```bash
# From project root directory
docker-compose -f docker-compose.dev.yml up
```

This starts everything at once.

─────────────────────────────────────────────────────────────────────────────

## Troubleshooting

**If you see "Docker daemon not running":**
1. Open Docker Desktop application
2. Wait 30 seconds for it to start
3. Try the command again

**If port 27017 is already in use:**
```bash
# Use a different port
docker run -d -p 27018:27017 --name mongodb-dev mongo:5.0
```

Then update `config/development.yml`:
```yaml
mongodb:
  uri: 'mongodb://localhost:27018/frm-boilerplate-dev'
```

**To stop MongoDB later:**
```bash
docker stop mongodb-dev
```

**To remove MongoDB container:**
```bash
docker rm mongodb-dev
```

─────────────────────────────────────────────────────────────────────────────

## Current Status

✅ Flask application code is ready
✅ Tests are ready to run
⏳ Waiting for: Docker Desktop to be running + MongoDB container
