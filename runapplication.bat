@echo off
echo Starting Spaced Repetition Vocabulary Trainer...

start "Backend" cmd /k "call .venv\Scripts\activate.bat && python -m uvicorn backend.main:app --reload"

timeout /t 3

cd frontend
start "Frontend" cmd /k "npm.cmd run dev"

echo Application started!
pause