@'
# Spaced Repetition Vocabulary Trainer

## Project Overview
A web application designed to help users learn and remember vocabulary through scheduled revisions.

It uses the SM-2 spaced repetition algorithm to calculate the next review date based on the user's performance.

## Technologies Used
- Python
- FastAPI
- SQLite
- ReactJS
- Axios
- SQLAlchemy
- Alembic
- Pytest
- OpenAPI Generator

## Features
- Add vocabulary words.
- View all saved words.
- View words due for revision.
- Review words using scores from 0 to 5.
- Calculate review intervals using SM-2.
- Maintain review history.
- Delete vocabulary words.

## Project Structure
- backend/ - Backend application.
- frontend/ - ReactJS user interface.
- tests/ - Automated tests.
- alembic/ - Database migrations.
- sdk/ - Generated Python SDK.
- setupdev.bat - Development setup.
- runapplication.bat - Application startup.

## Installation
1. Clone the repository.
2. Open the project folder.
3. Run setupdev.bat.

## Running the Application
Run runapplication.bat.

- Backend: http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs
- Frontend: http://localhost:5173

## Running Tests
python -m pytest -v

## API Endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| POST | /words/ | Add a word |
| GET | /words/ | Get all words |
| GET | /words/due/ | Get words due for review |
| POST | /words/{word_id}/review/ | Review a word |
| GET | /words/history/ | View review history |
| DELETE | /words/{word_id} | Delete a word |

## Python SDK
Generated using OpenAPI Generator from the FastAPI OpenAPI specification.

## Author
Harini G. K.
'@ | Set-Content -Encoding UTF8 README.md