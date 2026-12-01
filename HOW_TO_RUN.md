# How to Run EdTech Guard Application

## Prerequisites
- Node.js installed
- Python 3.x installed
- Virtual environment set up

## Starting the Application

### Method 1: Run Both Frontend & Backend

#### Terminal 1 - Frontend:
```bash
# Navigate to project
cd d:\computer\edtech-guard

# Run frontend
npm run frontend:dev
```

#### Terminal 2 - Backend:
```bash
# Navigate to project
cd d:\computer\edtech-guard

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Run backend with uvicorn
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

Alternative backend command:
```bash
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

### Method 2: Quick Start Scripts

**Frontend only:**
```bash
cd d:\computer\edtech-guard
npm run frontend:dev
```

**Frontend build:**
```bash
cd d:\computer\edtech-guard
npm run frontend:build
```

## Default URLs After Starting

- **Frontend (Vite dev server)**: http://localhost:5173
- **Backend (FastAPI)**: http://localhost:8000
- **Backend API docs**: http://localhost:8000/docs

## Troubleshooting

### Error: "Missing script: dev"
**Problem**: You're in the wrong directory (C:\Users\LENOVO instead of project folder)

**Solution**: 
```bash
cd d:\computer\edtech-guard
```

### Error: "can't open file 'backend\main.py'"
**Problem**: Running from wrong directory or wrong command

**Solution**:
```bash
# Make sure you're in project root
cd d:\computer\edtech-guard

# Use the full module path
uvicorn backend.app.main:app --reload
```

### Error: "uvicorn not found"
**Problem**: Virtual environment not activated

**Solution**:
```bash
cd d:\computer\edtech-guard
.venv\Scripts\activate
pip install uvicorn
```

### Error: Firebase unauthorized domain
**Problem**: localhost not added to Firebase Console

**Solution**: 
1. Go to https://console.firebase.google.com/project/edtech-guard/authentication/settings
2. Add "localhost" to Authorized domains
3. Restart dev server

## Stopping the Servers

Press `Ctrl + C` in each terminal window to stop the servers.

## Common Workflows

**Fresh start:**
```bash
# Terminal 1
cd d:\computer\edtech-guard
npm run frontend:dev

# Terminal 2
cd d:\computer\edtech-guard
.venv\Scripts\activate
uvicorn backend.app.main:app --reload
```

**After code changes:**
- Frontend: Auto-reloads (Vite hot reload)
- Backend: Auto-reloads (uvicorn --reload flag)
- No need to restart manually

**Production build:**
```bash
cd d:\computer\edtech-guard
npm run frontend:build
firebase deploy
```
