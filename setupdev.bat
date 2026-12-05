@echo off
cd /d "%~dp0"

echo Setting up Vocabulary Trainer...

if not exist .venv (
    python -m venv .venv
)

call .venv\Scripts\activate.bat

python -m pip install --upgrade pip
pip install fastapi uvicorn sqlalchemy alembic pytest httpx

echo Installing frontend dependencies...

cd frontend
call npm.cmd install
cd ..

echo.
echo Project setup completed successfully!
pause