
@echo off
echo Starting Backend (FastAPI)...
start cmd /k "cd backend && uvicorn main:app --reload"

timeout /t 5

echo Starting Frontend (Vite)...
start cmd /k "cd frontend && npm run dev"

echo Both Backend and Frontend are running.
