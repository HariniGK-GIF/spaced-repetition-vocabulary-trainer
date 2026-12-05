from fastapi import FastAPI

app = FastAPI(
    title="Spaced Repetition Vocabulary Trainer",
    description="An API for learning vocabulary using spaced repetition.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Vocabulary Trainer API!",
        "status": "Running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }