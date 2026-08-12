@echo off
set ROOT=%~dp0

echo Stopping any existing servers on ports 8000 and 5173...
for /f "tokens=5" %%p in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
    taskkill /F /PID %%p >null 2>&1
)
for /f "tokens=5" %%p in ('netstat -ano ^| findstr :5173 ^| findstr LISTENING') do (
    taskkill /F /PID %%p >null 2>&1
)
timeout /t 2 /nobreak >null
echo Ports cleared.

echo Starting EdTech Guard Backend...
REM Use the venv python directly (no reliance on activate/uvicorn on PATH) and
REM scope --reload to backend\app so the watcher ignores local_db.json archives,
REM node_modules and .venv (which live under the project root).
start "EdTech Guard Backend" cmd /k "cd /d %ROOT% && %ROOT%.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload --reload-dir backend\app --no-use-colors"
timeout /t 3 /nobreak >null

echo Starting EdTech Guard Frontend...
start "EdTech Guard Frontend" cmd /k "cd /d %ROOT%frontend && npm run dev"

echo.
echo Both servers are starting.
echo   Backend:  http://127.0.0.1:8000
echo   Frontend: http://localhost:5173
echo You may close this window.
